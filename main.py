from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def greet():
    return "welcome to shopping trac"
# FIXED: Changed the second ID to 2 so it is unique
products = [
    Product(id=1, name="phone", description="budget phone", price=98, quantity=10),
    Product(id=2, name="TABLET", description="tablet", price=30, quantity=23),
    Product(id=3, name="TABLET", description="tablet", price=30, quantity=23),
    Product(id=4, name="something", description="tablet", price=30, quantity=23),
]

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initializes database with default products if empty"""
    db=session()
    count= db.query(database_models.Product).count
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    #db= session()
    #db.query()
    db_products=db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id== id).first()
    if db_product:
        return db_product  # Also: this should be db_product, not product
    return "Not found "

@app.post("/products")
def add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product:Product,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "product updated"
    else:
        return "No product found "

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    # we are using this code for the id

    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return " product is deleted sucessfully"
    else:
        return "product not found "
