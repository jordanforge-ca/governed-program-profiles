# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Tell IndexNow search engines (including Bing) that the site's pages changed.

Run by the Website workflow after each deployment to main. Assistants such as
Microsoft Copilot and ChatGPT find pages largely through Bing's index, and a new
site can wait weeks to be crawled. IndexNow asks for a crawl without needing a
Webmaster Tools account. The key is public by design: the protocol proves site
ownership by serving the same key at https://<site>/<key>.txt, which build.py
publishes.

Usage: python site/indexnow.py [site-url]
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

SITE_URL = (sys.argv[1] if len(sys.argv) > 1 else "https://profiles.jordanforge.ca/").rstrip("/") + "/"
KEY = (Path(__file__).parent / "indexnow-key.txt").read_text(encoding="utf-8").strip()
EXTRA = ["llms.txt", "llms-full.txt", "demo/profiles.txt", "demo/demo-prompt.txt", "demo/fallback-prompt.txt"]


def main() -> int:
    with urllib.request.urlopen(SITE_URL + "sitemap.xml", timeout=30) as r:
        urls = re.findall(r"<loc>([^<]+)</loc>", r.read().decode("utf-8"))
    urls += [SITE_URL + u for u in EXTRA]
    host = re.sub(r"^https?://([^/]+)/.*$", r"\1", SITE_URL)
    payload = {"host": host, "key": KEY, "keyLocation": f"{SITE_URL}{KEY}.txt", "urlList": urls}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow answered HTTP {r.status} for {len(urls)} URLs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
