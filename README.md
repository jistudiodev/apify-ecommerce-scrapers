# Unified E-Commerce, Social & B2B Scrapers SDK (20+ Zero-Proxy Apify Actors)

A single zero-dependency **Python & Node.js SDK + CLI** to extract structured JSON across **Vinted**, **Tokopedia**, **Shopee**, **TikTok Shop**, **Goofish (Xianyu / 闲鱼)**, **1688**, **AliExpress**, **Lazada**, **Shopify Stores**, **Airbnb**, **Skyscanner**, **App Store/Google Play**, and **Enterprise B2B/Gov/Real Estate** datasets — with **zero proxies** and **`$0` start fee** on Apify Cloud.

[![Apify Store](https://img.shields.io/badge/Apify%20Suite-25%20Actors-00C853?style=for-the-badge)](https://apify.com/jistudio)
[![CI](https://github.com/jistudiodev/apify-ecommerce-scrapers/actions/workflows/ci.yml/badge.svg)](https://github.com/jistudiodev/apify-ecommerce-scrapers/actions/workflows/ci.yml)

---

## Supported Marketplaces (Zero Proxy @ 256 MB RAM)

| Key | Platform | Highlights | Apify Store |
| :--- | :--- | :--- | :---: |
| `vinted` | Vinted (`18+` domains) | Buyer fees, total checkout price, sizes, seller wardrobes | [`vinted-scraper`](https://apify.com/jistudio/vinted-scraper) |
| `tokopedia` | Tokopedia Indonesia | IDR prices, `"rb+"` sold counts, 64-bit shops, masked reviews | [`tokopedia-scraper`](https://apify.com/jistudio/tokopedia-scraper) |
| `shopee` | Shopee (`8` SEA/LATAM markets) | Unrounded sold counts, Live bags, multi-image HD & shop stats | [`shopee-scraper`](https://apify.com/jistudio/shopee-scraper) |
| `tiktok_shop` | TikTok & TikTok Shop | SEA/US/UK shop cart anchors, shop names, watermark-free MP4 | [`tiktok-shop-scraper`](https://apify.com/jistudio/tiktok-shop-scraper) |
| `goofish` | Goofish / Xianyu (闲鱼) | Resale prices, fresh 2025/2026 pools, `wantCount`, seller credit | [`goofish-xianyu-scraper`](https://apify.com/jistudio/goofish-xianyu-scraper) |
| `1688` | 1688 China Wholesale | MOQ tiers, factory wholesale prices, EN/中文 sourcing | [`1688-wholesale-scraper`](https://apify.com/jistudio/1688-wholesale-scraper) |
| `aliexpress` | AliExpress Global | Multi-currency SKUs, shipping, reviews | [`aliexpress-scraper`](https://apify.com/jistudio/aliexpress-scraper) |
| `lazada` | Lazada SEA (`6` markets) | Regional catalog, discounts, verified buyer reviews | [`lazada-scraper`](https://apify.com/jistudio/lazada-scraper) |
| `shopify_spy` | Shopify Stores | Variants, stock, theme & 50+ installed Shopify apps | [`shopify-store-products-spy`](https://apify.com/jistudio/shopify-store-products-spy) |
| `airbnb` | Airbnb Stays | 48 fields, itemized prices & city comparisons | [`airbnb-listings-prices-scraper`](https://apify.com/jistudio/airbnb-listings-prices-scraper) |
| `skyscanner` | Skyscanner Flights | Live multi-airline fares, calendar & everywhere routes | [`skyscanner-flights-scraper`](https://apify.com/jistudio/skyscanner-flights-scraper) |

---

## Quickstart

### CLI
```bash
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
python cli.py vinted --input '{"mode":"search_items","country":"uk","searchText":"nike dunk","maxItems":10}'
python cli.py tokopedia --input '{"mode":"search_products","keywords":["skintific"],"maxItems":10}'
python cli.py shopee --input '{"action":"daily_discover","country":"id","limit":10}'
```

### Python
```python
from python.apify_suite import ApifyEcommerceClient

client = ApifyEcommerceClient()
vinted = client.run("vinted", {"country": "fr", "searchText": "carhartt", "maxItems": 10})
tokopedia = client.run("tokopedia", {"keywords": ["iphone 15"], "officialStoreOnly": True, "maxItems": 10})
```

### Links
- **Live Hub**: https://github.com/jistudiodev
- **Apify Store**: https://apify.com/jistudio
