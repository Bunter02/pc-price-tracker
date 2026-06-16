from app.database import SessionLocal
from app import models

db = SessionLocal()

# Add a product
product = models.Product(name="AMD Ryzen 7 9800X3D", category="CPU")
db.add(product)
db.flush()

# Add retailer links — paste in real URLs from Scan and Amazon
db.add(models.RetailerLink(product_id=product.id, retailer="Scan", url="https://www.scan.co.uk/products/amd-ryzen-7-9800x3d"))
db.add(models.RetailerLink(product_id=product.id, retailer="Amazon UK", url="https://www.amazon.co.uk/dp/B0CL5VQ36Z"))

db.commit()
print(f"Added product: {product.name} with id={product.id}")
db.close()