# Data

The full dataset is not committed here. It is regenerated on demand from the source site's public sitemap index so the counts never go stale in this repo.

```bash
python3 scripts/build.py --sitemap https://www.temu.fyi/sitemap.xml --out data/products.csv
```

This writes `data/products.csv` with 12,506 rows plus a header (snapshot measurement: 2026-12-17). Columns: `slug`, `title`, `url`. This is a URL index, not a price feed.

The script fetches the sitemap index and its 14 shard files, needs no API key, and does not scrape product content — it only reads the sitemaps the site publishes for search engines.
