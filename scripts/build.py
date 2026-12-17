#!/usr/bin/env python3
"""Regenerate products.csv (URL index only) from the public sitemap index. No API key."""
import argparse, csv, re, urllib.request

APEX = "https://www.temu.fyi"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "open-data-builder/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def locs(xml):
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def title_from_slug(slug):
    s = re.sub(r"\.html$", "", slug)
    return re.sub(r"[-_]+", " ", s).strip().title()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sitemap", default=APEX + "/sitemap.xml")
    ap.add_argument("--out", default="data/products.csv")
    a = ap.parse_args()

    shards = locs(fetch(a.sitemap))
    urls = []
    for s in shards:
        urls += locs(fetch(s))
    urls = list(dict.fromkeys(urls))
    prods = [u for u in urls if re.match(r"^https://www\.temu\.fyi/products/", u)]

    rows = []
    for u in prods:
        slug = u.rsplit("/products/", 1)[1].strip("/")
        rows.append({"slug": slug, "title": title_from_slug(slug), "url": u})

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "title", "url"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    main()
