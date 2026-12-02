
from app.database import SessionLocal
from app.models import Plan

db = SessionLocal()

plans = [
    Plan(
        name="Basic",
        price=99,
        duration_days=30,
        description="Basic streaming access"
    ),
    Plan(
        name="Standard",
        price=199,
        duration_days=30,
        description="Standard streaming access"
    ),
    Plan(
        name="Premium",
        price=299,
        duration_days=30,
        description="Premium streaming access"
    )
]

try:
    for plan in plans:
        existing = db.query(Plan).filter(
            Plan.name == plan.name
        ).first()

        if not existing:
            db.add(plan)

    db.commit()
    print("Subscription plans added successfully!")

finally:
    db.close()
