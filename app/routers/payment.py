from fastapi import HTTPException,Depends,APIRouter
from app.models import Payment
from sqlalchemy.orm import Session
from app.core.dependencies import get_db,get_current_user
from app.core.razorpay_client import client,RAZORPAY_KEY_ID
from app.models import Plan, Payment, User,Subscription
from app.schemas.payment import PaymentVerification
from datetime import datetime,timezone,timedelta



router = APIRouter(prefix="/payment",tags=["Payments"])

@router.post("/create-order/{plan_id}")
def create_payment_order(
    plan_id:int,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_user)):

    plan = db.query(Plan).filter(Plan.id == plan_id,Plan.is_active == True).first()

    if not plan:
        raise HTTPException(status_code=404,detail="Subscription plan not found")

    amount = int(round(plan.price * 100))

    razorpay_order = client.order.create({
        "amount":amount,
        "currency":"INR",
        "payment_capture":1,
    })

    payment = Payment(
        user_id=current_user.id,
        plan_id=plan.id,
        razorpay_order_id=razorpay_order["id"],
        amount=amount,
        currency="INR",
        status="pending"
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return {
        "message": "Payment order created",
        "key_id": RAZORPAY_KEY_ID,
        "order_id": razorpay_order["id"],
        "amount": amount,
        "currency": "INR"
    }


@router.post("/verify")
def verify_payment(data:PaymentVerification,db:Session = Depends(get_db),current_user:User=Depends(get_current_user)):
     payment = db.query(Payment).filter(Payment.razorpay_order_id == data.razorpay_order_id,Payment.user_id == current_user.id).first() 

     if not payment:
         raise HTTPException(
             status_code=404,
             detail="Payment order not found"
         )

     if payment.status == "paid":
         return {"message":"Payment already verified"}

     try:
         client.utility.verify_payment_signature({
             "razorpay_payment_id":data.razorpay_payment_id,
             "razorpay_order_id":data.razorpay_order_id,
             "razorpay_signature":data.razorpay_signature
         })

         payment_details = client.payment.fetch(
             data.razorpay_payment_id
         )

         if (
                payment_details["order_id"] != payment.razorpay_order_id
                or payment_details["amount"] != payment.amount
                or payment_details["currency"] != payment.currency
                or payment_details["status"] != "captured"
            ):
                raise HTTPException(
                status_code=400,
                detail="Payment is not successfully captured"
               )

     except Exception:
          raise HTTPException(
             status_code=400,
             detail="Payment verification failed"  
          )

     payment.razorpay_payment_id = data.razorpay_payment_id
     payment.status = "paid"

     plan = db.query(Plan).filter(Plan.id == payment.plan_id).first()
     now = datetime.now(timezone.utc)

     subscription = Subscription(
          user_id = current_user.id,
          plan_id = plan.id,
          status = "active",
          start_date= now,
          end_date=now + timedelta(days=plan.duration_days)
     )

     db.add(subscription)
     db.commit()

     return {
        "message": "Payment verified successfully",
        "status": payment.status
    }
