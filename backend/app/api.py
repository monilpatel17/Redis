from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from models import model, schemas
from database.databaseSQL import SessionLocal, engine


# Create all tables in the database
model.Base.metadata.create_all(bind = engine)

# Create the FastAPI application
app = FastAPI()

# Add CORS middleware to allow react frontend to connect
app.add_middleware(
    CORSMiddleware, 
    allow_origins = ["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"], # Allow all HTTP methods
    allow_headers = ["*"], # Allow all headers
)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    
    finally:
        db.close()

# Create -  Add a new item
@app.post("/items/", response_model = schemas.Item)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = model.Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# READ - Get all items
@app.get("/items/", response_model = list[schemas.Item])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(model.Item).offset(skip).limit(limit).all()
    return items

# Read - Get a single item by ID
@app.get("/items/{item_id}", response_model = schemas.Item)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(model.Item).filter(model.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code = 404, detail = "Item not found")
    
    return item

# Update - Update an existing item
@app.put("/items/{item_id}", response_model = schemas.Item)
def update_item(item_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(model.Item).filter(model.Item.id == item_id).first()
    
    if db_item is None:
        raise HTTPException(status_code = 404, detail = "Item not found")
    
    for field, value in item.dict().items():
        setattr(db_item, field, value)
    
    db.commit()
    db.refresh(db_item)
    return db_item

# DELETE - Remove an item
@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(model.Item).filter(model.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code = 404, detail = "Item not found")
    
    db.delete(item)
    db.commit()
    return {"message": "Item deleted successfully"}