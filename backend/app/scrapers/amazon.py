import asyncio
import threading
from playwright.async_api import async_playwright
from datetime import datetime, timezone
from .base import BaseScraper, PriceResult

class AmazonScraper(BaseScraper):
    retailer_name = "Amazon UK"

    def scrape(self, url: str) -> PriceResult:
        result = [None]

        def run_in_thread():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                result[0] = loop.run_until_complete(self._scrape_async(url))
            finally:
                loop.close()

        thread = threading.Thread(target=run_in_thread)
        thread.start()
        thread.join()
        return result[0]

    async def _scrape_async(self, url: str) -> PriceResult:
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                page = await browser.new_page()

                await page.set_extra_http_headers({
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0.0.0"
                })

                await page.goto(url, timeout=30000)
                await page.wait_for_timeout(2000)

                price = None
                price_element = await page.query_selector("span.a-price span.a-offscreen")
                if price_element:
                    text = await price_element.inner_text()
                    price = float(text.replace("£", "").replace(",", "").strip())

                stock_element = await page.query_selector("#availability span")
                in_stock = False
                if stock_element:
                    stock_text = await stock_element.inner_text()
                    in_stock = "in stock" in stock_text.lower()

                await browser.close()

        except Exception as e:
            print(f"Amazon scrape failed for {url}: {e}")
            return PriceResult(
                retailer=self.retailer_name,
                product_url=url,
                price=None,
                in_stock=False,
                scraped_at=datetime.now(timezone.utc).isoformat()
            )

        return PriceResult(
            retailer=self.retailer_name,
            product_url=url,
            price=price,
            in_stock=in_stock,
            scraped_at=datetime.now(timezone.utc).isoformat()
        )