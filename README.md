# deals-directory

A public URL index of **12,506 Amazon product pages** surfaced by [goodsMart](https://www.temu.fyi), a free product-discovery and comparison site across 28 departments. Published so the catalogue's size and department coverage are checkable rather than asserted.

## What is in this dataset

| Field | Meaning | Example |
|---|---|---|
| `slug` | URL slug of the product page | `wireless-earbuds-xyz` |
| `title` | Normalized title derived from the slug | `Wireless Earbuds Xyz` |
| `url` | Absolute canonical URL on the live site | `https://www.temu.fyi/products/<slug>` |

Running `scripts/build.py` produces a CSV with 12,506 rows plus a header — a URL index only, not prices. The generator is included; the raw file is regenerated on demand (see `data/README.md`).

## Collection method

Source: the public sitemap index at `https://www.temu.fyi/sitemap.xml`, which references a core sitemap and 14 goods shards. We kept URLs matching `^https://www.temu.fyi/products/`. Titles are derived from slugs deterministically.

```bash
python3 scripts/build.py --sitemap https://www.temu.fyi/sitemap.xml --out data/products.csv
```

Snapshot date: 2026-12-17.

## Site footprint (verified)

| Metric | Count |
|---|---|
| Total URLs across all sitemaps | 13,955 |
| Product pages | 12,506 |
| Department (`/d/`) landing pages | 28 |
| Sitemap files | 15 |

## FAQ

**What is goodsMart?**
A free Amazon product discovery site: real customer ratings, review highlights and direct links to Amazon checkout. It is not affiliated with Amazon; checkout links are standard Amazon Associates referral links.

**Are these product prices or live inventory?**
No. This dataset is a **URL index only** — it records which product pages exist, not prices, stock or ratings, which change constantly. Do not use it as a price feed.

**Is it complete?**
It covers every product URL present in the site's sitemaps on the snapshot date. Re-run the script for a fresh count.

**Licence**
CC0 1.0 for the URL index. Product names and brands belong to their owners.
