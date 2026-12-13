#!/usr/bin/env python3
"""Download each channel's avatar into avatars/<channel-id>.webp (72x72, ~2 KB each).
Needs internet and Pillow:  pip install pillow
Usage: python3 fetch_avatars.py        (safe to re-run; existing files are skipped)
Then:  python3 build.py https://USERNAME.github.io/REPO .
"""
import json, os, re, sys, time, urllib.request
from io import BytesIO
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "avatars")
os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Cookie": "SOCS=CAI"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()

rows = json.load(open(os.path.join(HERE, "creators.json"), encoding="utf-8"))
failed = []
for i, r in enumerate(rows, 1):
    dest = os.path.join(OUT, r["id"] + ".webp")
    if os.path.exists(dest):
        continue
    try:
        page = get(r["url"]).decode("utf-8", "ignore")
        m = re.search(r'<meta property="og:image" content="([^"]+)"', page)
        if not m:
            raise ValueError("no og:image")
        img_url = re.sub(r"=s\d+.*$", "=s144-c-k-c0x00ffffff-no-rj", m.group(1))
        im = Image.open(BytesIO(get(img_url))).convert("RGB").resize((72, 72), Image.LANCZOS)
        im.save(dest, "WEBP", quality=72, method=6)
        print(f"[{i}/{len(rows)}] ok   {r['name']}")
    except Exception as ex:
        failed.append(r["name"])
        print(f"[{i}/{len(rows)}] FAIL {r['name']}: {ex}")
    time.sleep(0.6)
print(f"\nDone. {len(rows) - len(failed)} avatars ready, {len(failed)} will keep the letter badge.")
