from apscheduler.schedulers.background import BackgroundScheduler
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, crud
from .scrapers.ebuyer import ScanScraper
from .scrapers.amazon import AmazonScraper
import os

SCRAPERS = {
    "ebuyer": ScanScraper(),
    "Amazon UK": AmazonScraper(),
}

def run_all_scrapers():
    print("Starting scrape run...")
    db: Session = SessionLocal()
    try:
        links = db.query(models.RetailerLink).all()
        for link in links:
            scraper = SCRAPERS.get(link.retailer)
            if not scraper:
                print(f"No scraper for {link.retailer}, skipping")
                continue

            result = scraper.scrape(link.url)
            if result.price is not None:
                crud.save_price_record(
                    db,
                    product_id=link.product_id,
                    retailer=result.retailer,
                    price=result.price,
                    in_stock=result.in_stock,
                    scraped_at=result.scraped_at
                )
                print(f"  Saved: {link.retailer} - £{result.price}")
            else:
                print(f"  Failed to get price from {link.retailer} for {link.url}")
    finally:
        db.close()

def start_scheduler():
    interval_hours = int(os.getenv("SCRAPE_INTERVAL_HOURS", 6))
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_all_scrapers, "interval", hours=interval_hours)
    scheduler.start()
    run_all_scrapers()
    return scheduler