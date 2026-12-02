from sqlalchemy import Column, Integer, String, Float, Boolean
from app.database import Base


class Plan(Base):
    __tablename__ = "plans"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    duration_days = Column(Integer, default=30)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)