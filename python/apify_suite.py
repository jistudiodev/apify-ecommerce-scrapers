"""Unified zero-dependency Python wrapper for all JiStudio E-Commerce, Sourcing, Travel & B2B Apify Actors."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any


ACTORS = {
    "vinted": "jistudio~vinted-scraper",
    "tokopedia": "jistudio~tokopedia-scraper",
    "shopee": "jistudio~shopee-scraper",
    "shopee_product": "jistudio~shopee-product-scraper",
    "tiktok_shop": "jistudio~tiktok-shop-scraper",
    "goofish": "jistudio~goofish-xianyu-scraper",
    "1688": "jistudio~1688-wholesale-scraper",
    "aliexpress": "jistudio~aliexpress-scraper",
    "lazada": "jistudio~lazada-scraper",
    "shopify_spy": "jistudio~shopify-store-products-spy",
    "airbnb": "jistudio~airbnb-listings-prices-scraper",
    "skyscanner": "jistudio~skyscanner-flights-scraper",
    "appstore_aso": "jistudio~appstore-google-play-reviews-aso",
    "b2b_intent": "jistudio~b2b-buying-intent-scraper",
    "redfin": "jistudio~redfin-real-estate-deals",
    "seek_jobs": "jistudio~seek-au-nz-jobs-scraper",
    "sec_yc": "jistudio~sec-form-d-yc-startup-funding",
    "biotech_fda": "jistudio~biotech-clinical-trials-fda-intel",
    "gov_tenders": "jistudio~global-government-tenders-intel",
    "us_offmarket": "jistudio~us-offmarket-permits-tax-liens",
}


class ApifyEcommerceClient:
    """Unified zero-dependency runner for JiStudio's zero-proxy Apify fleet."""

    def __init__(self, apify_token: str | None = None, timeout: int = 120) -> None:
        self.apify_token = apify_token or os.environ.get("APIFY_TOKEN") or ""
        if not self.apify_token:
            raise ValueError("Missing APIFY_TOKEN.")
        self.timeout = timeout

    def run(self, marketplace: str, actor_input: dict[str, Any], *, memory_mb: int = 256) -> list[dict[str, Any]]:
        actor_id = ACTORS.get(marketplace, marketplace)
        url = f"https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?{urllib.parse.urlencode({'token': self.apify_token, 'memory': memory_mb})}"
        req = urllib.request.Request(
            url,
            data=json.dumps(actor_input).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
