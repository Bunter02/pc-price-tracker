from dataclasses import dataclass
from typing import Optional

@dataclass
class PriceResult:
    retailer: str
    product_url: str
    price: Optional[float]
    in_stock: bool
    scraped_at: str

class BaseScraper:
    retailer_name: str = "unknown"

    def scrape(self, url: str) -> PriceResult:
        raise NotImplementedError("Each scraper must implement scrape()")