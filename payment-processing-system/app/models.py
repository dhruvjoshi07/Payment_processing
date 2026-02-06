from sqlalchemy import Column, String, Float, Integer
from .database import Base

class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(String, primary_key=True, index=True)
    user_id = Column(String)
    amount = Column(Float)
    currency = Column(String)
    status = Column(String)  # INITIATED, SUCCESS, FAILED
    retry_count = Column(Integer, default=0)
