from pydantic import BaseModel,Field
from datetime import datetime


class PlanResponse(BaseModel):
    id:int
    name:str
    price:float
    duration_days:int
    description:str | None

    model_config = {"from_attributes":True}




class SubscriptionResponse(BaseModel):
    id:int
    plan_id:int
    status:str
    end_date: datetime

    model_config = {"from_attributes":True}

    