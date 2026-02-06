from sqlalchemy.orm import Session
from .models import Payment
def get_payment_status(db: Session, payment_id: str):
    return db.query(Payment).filter(
        Payment.payment_id == payment_id
    ).first()

def process_payment(db: Session, payment_id, user_id, amount, currency):
    # 🔒 Idempotency check
    existing = db.query(Payment).filter(
        Payment.payment_id == payment_id
    ).first()

    if existing:
        return existing

    payment = Payment(
        payment_id=payment_id,
        user_id=user_id,
        amount=amount,
        currency=currency,
        status="INITIATED",
        retry_count=0
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    try:
        # Simulated gateway call
        if amount > 5000:
            raise Exception("Payment gateway failure")

        payment.status = "SUCCESS"
    except Exception:
        payment.status = "FAILED"
        payment.retry_count += 1

    db.commit()
    return payment
