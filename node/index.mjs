export const ACTORS = {
  vinted: "jistudio~vinted-scraper",
  tokopedia: "jistudio~tokopedia-scraper",
  shopee: "jistudio~shopee-scraper",
  tiktok_shop: "jistudio~tiktok-shop-scraper",
  goofish: "jistudio~goofish-xianyu-scraper",
  "1688": "jistudio~1688-wholesale-scraper",
  aliexpress: "jistudio~aliexpress-scraper",
  lazada: "jistudio~lazada-scraper",
  shopify_spy: "jistudio~shopify-store-products-spy",
  airbnb: "jistudio~airbnb-listings-prices-scraper",
  skyscanner: "jistudio~skyscanner-flights-scraper",
};

export async function runActor(marketplace, input, { token = process.env.APIFY_TOKEN, memoryMb = 256 } = {}) {
  if (!token) throw new Error("Missing APIFY_TOKEN");
  const actorId = ACTORS[marketplace] || marketplace;
  const res = await fetch(`https://api.apify.com/v2/acts/${actorId}/run-sync-get-dataset-items?token=${encodeURIComponent(token)}&memory=${memoryMb}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(input),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${(await res.text()).slice(0, 240)}`);
  return res.json();
}
