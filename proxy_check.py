#!/usr/bin/env python3
"""
Proxy Batch Connectivity, Latency & ISP/ASN Checker (HTTP / SOCKS5)
Supports mixed proxy formats & automatic URL-encoding for special password chars.

Online Formatter (100% local browser): https://aabip.com/docs/proxy-formatter.html
Full Docs & Guides (37 articles):      https://aabip.com/docs/
"""

import argparse
import concurrent.futures
import sys
import time
from urllib.parse import quote

try:
    import requests
except ImportError:
    print("[ERROR] Missing dependency. Please run: pip install 'requests[socks]'")
    sys.exit(1)


def parse_proxy_line(raw: str, default_scheme: str = "http"):
    line = raw.strip()
    if not line or line.startswith("#"):
        return None

    scheme = default_scheme.lower()
    host = port = user = password = ""

    if "://" in line:
        scheme_part, rest = line.split("://", 1)
        scheme = scheme_part.lower()
        if "@" in rest:
            auth_part, host_part = rest.rsplit("@", 1)
            if ":" in auth_part:
                user, password = auth_part.split(":", 1)
            else:
                user = auth_part
        else:
            host_part = rest
        if ":" in host_part:
            host, port = host_part.rsplit(":", 1)
        else:
            return None
    else:
        parts = line.split(":")
        # Priority 1: ip:port:user:pass (password may contain '@' or ':')
        if len(parts) >= 4 and parts[1].strip().isdigit() and "@" not in parts[0]:
            host, port, user = parts[0], parts[1], parts[2]
            password = ":".join(parts[3:])
        # Priority 2: user:pass@ip:port
        elif "@" in line:
            auth_part, host_part = line.rsplit("@", 1)
            if ":" in auth_part:
                user, password = auth_part.split(":", 1)
            else:
                user = auth_part
            if ":" in host_part:
                host, port = host_part.rsplit(":", 1)
            else:
                return None
        # Priority 3: ip:port
        elif len(parts) == 2:
            host, port = parts
        else:
            return None

    host = host.strip()
    port = port.strip()
    if not host or not port.isdigit():
        return None

    req_scheme = "socks5h" if scheme == "socks5" else scheme
    needs_escape = any(c in password for c in "@:#%?/& ")

    if user or password:
        u_enc = quote(user, safe="")
        p_enc = quote(password, safe="")
        proxy_url = f"{req_scheme}://{u_enc}:{p_enc}@{host}:{port}"
    else:
        proxy_url = f"{req_scheme}://{host}:{port}"

    return {
        "raw": line,
        "host": host,
        "port": port,
        "scheme": req_scheme,
        "url": proxy_url,
        "needs_escape": needs_escape,
    }


def check_one(item: dict, timeout: float = 10.0) -> dict:
    proxies = {"http": item["url"], "https": item["url"]}
    t0 = time.perf_counter()
    try:
        resp = requests.get(
            "http://ip-api.com/json/?fields=status,message,countryCode,regionName,city,isp,as,hosting,query",
            proxies=proxies,
            timeout=timeout,
        )
        ms = int((time.perf_counter() - t0) * 1000)
        if resp.status_code == 407:
            return {**item, "ok": False, "ms": ms, "err": "HTTP 407 Auth Failed"}
        data = resp.json()
        if data.get("status") == "success":
            ip_type = "Datacenter/Hosting" if data.get("hosting") else "ISP/Residential"
            loc = f"{data.get('countryCode', '')}-{data.get('city', '')}".strip("-")
            return {
                **item,
                "ok": True,
                "ms": ms,
                "exit_ip": data.get("query", "-"),
                "loc": loc,
                "isp": data.get("isp", "-"),
                "asn": (data.get("as", "").split(" ")[0] if data.get("as") else "-"),
                "ip_type": ip_type,
                "err": "",
            }
        return {**item, "ok": False, "ms": ms, "err": data.get("message", "Lookup failed")}
    except requests.exceptions.ProxyError as e:
        ms = int((time.perf_counter() - t0) * 1000)
        msg = "407 Auth Failed" if "407" in str(e) else "Proxy Error"
        return {**item, "ok": False, "ms": ms, "err": msg}
    except requests.exceptions.ConnectTimeout:
        return {**item, "ok": False, "ms": int(timeout * 1000), "err": "Connect Timeout"}
    except Exception as e:
        ms = int((time.perf_counter() - t0) * 1000)
        return {**item, "ok": False, "ms": ms, "err": type(e).__name__}


def main():
    parser = argparse.ArgumentParser(
        description="Batch check HTTP/SOCKS5 proxies for latency, exit IP, ISP & ASN type."
    )
    parser.add_argument("-f", "--file", default="proxies.txt", help="Input proxy list file (default: proxies.txt)")
    parser.add_argument("-s", "--scheme", default="http", choices=["http", "socks5"], help="Default protocol for ip:port:user:pass lines")
    parser.add_argument("-t", "--timeout", type=float, default=10.0, help="Request timeout in seconds (default: 10)")
    parser.add_argument("-w", "--workers", type=int, default=10, help="Concurrent threads (default: 10)")
    parser.add_argument("-o", "--output", default="valid_proxies.txt", help="Save working proxies to file")
    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as fh:
            lines = fh.readlines()
    except FileNotFoundError:
        print(f"[ERROR] File not found: {args.file}")
        print("Tip: Copy proxies.example.txt to proxies.txt and add your proxies (one per line).")
        sys.exit(1)

    items = [p for ln in lines if (p := parse_proxy_line(ln, args.scheme))]
    if not items:
        print("[WARN] No valid proxy entries found in file.")
        sys.exit(0)

    print(f"Testing {len(items)} proxies (workers={args.workers}, timeout={args.timeout}s)...\n")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for res in pool.map(lambda x: check_one(x, args.timeout), items):
            results.append(res)
            tag = "[OK]  " if res["ok"] else "[FAIL]"
            esc_note = " (auto-escaped pwd)" if res["needs_escape"] else ""
            if res["ok"]:
                print(
                    f"{tag} {res['ms']:4d}ms | {res['exit_ip']:15s} | {res['loc']:16s} | "
                    f"{res['ip_type']:18s} | {res['asn']} {res['isp']}{esc_note}"
                )
            else:
                print(f"{tag} {res['ms']:4d}ms | {res['host']}:{res['port']} -> {res['err']}{esc_note}")

    valid = [r for r in results if r["ok"]]
    with open(args.output, "w", encoding="utf-8") as out:
        for r in valid:
            out.write(r["url"] + "\n")

    print("\n" + "=" * 72)
    print(f"Done: {len(valid)}/{len(results)} passed. Working list saved to: {args.output}")
    print("Online Batch Proxy Formatter (100% Local): https://aabip.com/docs/proxy-formatter.html")
    print("Proxy Selection & Troubleshooting Docs:    https://aabip.com/docs/")


if __name__ == "__main__":
    main()
