from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt

from app.database import get_db
from app.models.users import User
from app.security import decode_access_token

oauth2_schema = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(
        token:str= Depends(oauth2_schema),
        db:Session=Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"}
    )
    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        user_id = int(user_id)
    except (jwt.InvalidTokenError,ValueError,TypeError):
        raise credentials_exception
    user = db.query(User).filter(User.id==user_id).first()
    return user
#  jwt == header.payload.signature
    