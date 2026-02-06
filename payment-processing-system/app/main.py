from fastapi import FastAPI, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Base
from .payment_service import process_payment, get_payment_status

# -------------------------------------------------
# Create FastAPI app
# -------------------------------------------------
app = FastAPI(title="Payment Processing System")

# -------------------------------------------------
# Redirect root → docs (nice for demos)
# -------------------------------------------------
@app.get("/")
def root():
    return RedirectResponse(url="/docs")

# -------------------------------------------------
# Create DB tables
# -------------------------------------------------
Base.metadata.create_all(bind=engine)

# -------------------------------------------------
# DB Dependency
# -------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------------------------------
# POST: Create / Process Payment
# -------------------------------------------------
@app.post("/pay")
def pay(
    payment_id: str,
    user_id: str,
    amount: float,
    currency: str,
    db: Session = Depends(get_db)
):
    payment = process_payment(
        db=db,
        payment_id=payment_id,
        user_id=user_id,
        amount=amount,
        currency=currency
    )

    return {
        "payment_id": payment.payment_id,
        "status": payment.status,
        "retry_count": payment.retry_count
    }

# -------------------------------------------------
# GET: Payment Status
# -------------------------------------------------
@app.get("/payment/{payment_id}")
def payment_status(
    payment_id: str,
    db: Session = Depends(get_db)
):
    payment = get_payment_status(db, payment_id)

    if not payment:
        return {"error": "Payment not found"}

    return {
        "payment_id": payment.payment_id,
        "status": payment.status,
        "amount": payment.amount,
        "currency": payment.currency,
        "retry_count": payment.retry_count
    }
