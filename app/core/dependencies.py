from fastapi import Depends,HTTPException

from app.database import SessionLocal
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.subscription import Subscription
from app.core.security import verify_access_token
from fastapi.security import OAuth2PasswordBearer

from datetime import datetime,timedelta,timezone

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_db():
    db = SessionLocal()
    try:
       yield db
    finally:
        db.close()




def get_current_user(token:str = Depends(oauth2_scheme),db:Session = Depends(get_db)):
     user_id = verify_access_token(token)

     if user_id is None:
         raise HTTPException(
             status_code=401,
             detail="Invalid or expired token."
         )

     user = db.query(User).filter(User.id == int(user_id)).first()

     if user is None or not user.is_active:
         raise HTTPException(status_code=401,detail="User not found")

     return user



def get_active_subscription(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status == "active",
        Subscription.end_date > datetime.now(timezone.utc)
    ).order_by(
        Subscription.end_date.desc()
    ).first()

    if subscription is None:
        raise HTTPException(
            status_code=403,
            detail="An active subscription is required"
        )

    return subscription
         

     



        
