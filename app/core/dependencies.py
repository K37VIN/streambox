from fastapi import Depends,HTTPException

from app.database import SessionLocal
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_access_token
from fastapi.security import OAuth2PasswordBearer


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
         
         

     



        
