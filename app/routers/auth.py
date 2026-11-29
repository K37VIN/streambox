from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.user import User
from app.schemas.user import UserCreate,UserResponse,UserLogin,TokenResponse
from app.core.security import hash_password,verify_password,create_access_token
from app.core.dependencies import get_current_user



router = APIRouter(prefix="/auth",tags=["Authentication"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    



@router.post("/register",response_model=UserResponse,status_code=201)
def add_user(user:UserCreate,db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400,detail="Email already registered")

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login",response_model=TokenResponse)
def login_user(user:UserLogin,db:Session = Depends(get_db)):
    existing_user=db.query(User).filter(User.email==user.email).first()
    if not existing_user:
        raise HTTPException(status_code=401,detail="Invalid email or password")

    verified_pass = verify_password(user.password,hash_password(existing_user.password))

    if not verified_pass:
        raise HTTPException(status_code=401,detail="Invalid email or password")

    access_token = create_access_token(
            data = {"sub": str(existing_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me",response_model=UserResponse)
def get_my_profile(current_user:User = Depends(get_current_user)):
    return current_user