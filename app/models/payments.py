from sqlalchemy import Column,String,Integer,Float,DateTime,ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Payment(Base):
    __tablename__="payments"

    id=Column(Integer,primary_key=True,index=True)

    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    plan_id = Column(Integer,ForeignKey("plans.id"),nullable=False)

    razorpay_order_id = Column(String(100),unique=True,nullable=False)
    razorpay_payment_id = Column(String(100),unique=True,nullable=True)

    amount = Column(Integer,nullable=False)
    currency = Column(String(50),default="INR")
    status = Column(String,default="pending")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    
