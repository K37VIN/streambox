from datetime import timedelta,timezone,datetime

from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.models import Subscription,User,Plan
from app.core.dependencies import get_db,get_current_user
from app.schemas.subscription import PlanResponse,SubscriptionResponse


router = APIRouter(prefix="/subscriptions",tags=["Subscriptions"])


@router.post("/plans",response_model=list[PlanResponse])
def list_plans(db:Session = Depends(get_db)):
    return db.query(Plan).filter(Plan.is_active == True).all()

@router.get("/me", response_model=SubscriptionResponse | None)
def get_my_subscription(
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

    return subscription