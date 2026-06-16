from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from .database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    retailer_links = relationship("RetailerLink", back_populates="product")
    price_records = relationship("PriceRecord", back_populates="product")


class RetailerLink(Base):
    __tablename__ = "retailer_links"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    retailer = Column(String, nullable=False)
    url = Column(String, nullable=False)

    product = relationship("Product", back_populates="retailer_links")


class PriceRecord(Base):
    __tablename__ = "price_records"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    retailer = Column(String, nullable=False)
    price = Column(Float, nullable=True)
    in_stock = Column(Boolean, default=False)
    scraped_at = Column(DateTime, nullable=False)

    product = relationship("Product", back_populates="price_records")