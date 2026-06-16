from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import crud, models
from .database import get_db, engine
from .scheduler import start_scheduler

models.Base.metadata.create_all(bind=engine)

scheduler = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global scheduler
    scheduler = start_scheduler()
    yield
    if scheduler:
        scheduler.shutdown()

app = FastAPI(title="PC Price Tracker API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://your-frontend.vercel.app"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products")
def list_products(db: Session = Depends(get_db)):
    return crud.get_all_products(db)

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    result = crud.get_product_with_latest_prices(db, product_id)
    if not result:
        raise HTTPException(status_code=404, detail="Product not found")
    return result

@app.get("/products/{product_id}/history")
def price_history(product_id: int, retailer: str, days: int = 30, db: Session = Depends(get_db)):
    return crud.get_price_history(db, product_id, retailer, days)

@app.get("/deals")
def get_deals(db: Session = Depends(get_db)):
    products = crud.get_all_products(db)
    deals = []
    for product in products:
        result = crud.get_product_with_latest_prices(db, product.id)
        prices_in_stock = [p for p in result["prices"] if p.in_stock and p.price]
        if prices_in_stock:
            best = min(prices_in_stock, key=lambda p: p.price)
            deals.append({
                "product": product,
                "best_price": best.price,
                "best_retailer": best.retailer,
                "best_url": next(
                    (l.url for l in product.retailer_links if l.retailer == best.retailer), None
                )
            })
    deals.sort(key=lambda d: d["best_price"])
    return deals