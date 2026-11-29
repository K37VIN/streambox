from pwdlib import PasswordHash

import jwt
from datetime import datetime,timedelta,timezone
from app.core.config import (
    JWT_ALGORITHM,JWT_SECRET_KEY,ACCESS_TOKEN_EXPIRE_MINUTES
)
password_hashed = PasswordHash.recommended()

def hash_password(password:str):
    return password_hashed.hash(password)


def verify_password(password:str,hashed_password:str) -> bool:
    return password_hashed.verify(password,hashed_password)



def create_access_token(data:dict) -> str:
    # copy of the data -> expire time -> update the expiry to the copy -> encode using secret key and algorithm

    to_encode=data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp":expire})

    return jwt.encode(
        to_encode,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

def verify_access_token(token:str):
    try:
        payload=jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            return None

        return user_id

    except jwt.InvalidTokenError:
        return None
