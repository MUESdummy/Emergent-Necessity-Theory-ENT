"""Check only the 44 public citations identified by the 24 December access review."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import subprocess
from time import sleep
from urllib.parse import urlsplit

PIN = "b01b5de7a589fbd73c5d45bf694c2f4f8f57f0adb6f597e9935f1e4904e8d9f1"


def references(data):
    if sha256(data).hexdigest() != PIN:
        raise ValueError("Unexpected citation list")
    urls = [r["url"] for r in json.loads(data)["results"] if r["first_http"] in ("403", "503")]
    if len(urls) != len(set(urls)) or len(urls) != 44:
        raise ValueError("Unexpected citation count")
    return urls


def inspect(url):
    # Discard all response bodies, cookies and query parameters from the report.
    r = subprocess.run(["curl", "-q", "--silent", "--location", "--proto", "=https",
                        "--proto-redir", "=https", "--connect-timeout", "5", "--max-time", "15",
                        "--max-filesize", "5000000", "--max-redirs", "5", "--output", "/dev/null",
                        "--write-out", "%{http_code} %{url_effective} %{content_type}", url],
                       capture_output=True, text=True, timeout=25)
    fields = r.stdout.split(" ", 2)
    status = fields[0] if fields else "000"
    return dict(url=url, http=status, host=urlsplit(fields[1]).hostname if len(fields) > 1 else None,
                curl_exit=r.returncode, received=r.returncode == 0 and status.startswith("2"))


def inspect_host(urls):
    rows = []
    for url in urls:
        rows.append(inspect(url))
        sleep(1)
    return rows


def main():
    urls = references(Path(__file__).with_name("external-retries.json").read_bytes())
    groups = {}
    for u in urls:
        groups.setdefault(urlsplit(u).hostname, []).append(u)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = [entry for group in pool.map(inspect_host, groups.values()) for entry in group]
    if {r["url"] for r in rows} != set(urls):
        raise ValueError("Missing reference")
    print(json.dumps(dict(scope="Transport only. A response may be a challenge page.",
                          statuses=dict(Counter(r["http"] for r in rows)), results=rows), indent=2))


if __name__ == "__main__":
    main()
