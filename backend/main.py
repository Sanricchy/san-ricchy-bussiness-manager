from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SAN RICCHY Business Manager",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "company": "SAN RICCHY TECHNOLOGIES",
        "product": "Business Manager",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/customers", response_model=schemas.CustomerResponse)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    if customer.email:
        existing = db.query(models.Customer).filter(
            models.Customer.email == customer.email
        ).first()

        if existing:
            raise HTTPException(409, "Email already exists")

    record = models.Customer(**customer.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

@app.get("/customers")
def list_customers(
    search: str = Query(default="", max_length=100),
    db: Session = Depends(get_db)
):
    query = db.query(models.Customer)

    if search:
        query = query.filter(
            models.Customer.full_name.ilike(f"%{search}%")
        )

    return query.order_by(models.Customer.id.desc()).all()

@app.get("/customers/{customer_id}")
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    record = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not record:
        raise HTTPException(404, "Customer not found")

    return record

@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: int,
    updated: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    record = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not record:
        raise HTTPException(404, "Customer not found")

    if updated.email:
        duplicate = db.query(models.Customer).filter(
            models.Customer.email == updated.email,
            models.Customer.id != customer_id
        ).first()

        if duplicate:
            raise HTTPException(409, "Email already in use")

    for key, value in updated.model_dump().items():
        setattr(record, key, value)

    db.commit()
    db.refresh(record)
    return record

@app.delete("/customers/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    record = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not record:
        raise HTTPException(404, "Customer not found")

    db.delete(record)
    db.commit()
    return {"message": "Customer deleted successfully"}