from sqlalchemy.orm import Session
from . import models
from datetime import datetime, timezone

def get_all_products(db: Session):
    return db.query(models.Product).all()

def get_product_with_latest_prices(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        return None

    latest_prices = (
        db.query(models.PriceRecord)
        .filter(models.PriceRecord.product_id == product_id)
        .order_by(models.PriceRecord.scraped_at.desc())
        .all()
    )

    seen_retailers = set()
    unique_latest = []
    for record in latest_prices:
        if record.retailer not in seen_retailers:
            seen_retailers.add(record.retailer)
            unique_latest.append(record)

    return {"product": product, "prices": unique_latest}

def get_price_history(db: Session, product_id: int, retailer: str, days: int = 30):
    from datetime import timedelta
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    return (
        db.query(models.PriceRecord)
        .filter(
            models.PriceRecord.product_id == product_id,
            models.PriceRecord.retailer == retailer,
            models.PriceRecord.scraped_at >= cutoff
        )
        .order_by(models.PriceRecord.scraped_at.asc())
        .all()
    )

def save_price_record(db: Session, product_id: int, retailer: str, price, in_stock: bool, scraped_at: str):
    record = models.PriceRecord(
        product_id=product_id,
        retailer=retailer,
        price=price,
        in_stock=in_stock,
        scraped_at=datetime.fromisoformat(scraped_at)
    )
    db.add(record)
    db.commit()
    return record