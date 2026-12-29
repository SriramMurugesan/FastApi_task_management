import os
from pwdlib import PasswordHash
import jwt
from datetime import datetime,timedelta,timezone
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM","HS256")
ACCESS_TOKEN_EXPIRE_MINUTES=os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","30")

password_hash = PasswordHash.recommended()

def hash_password(password:str)->str:
    return password_hash(password)
def verify_password(plain_password:str,hashed_password:str)->bool:
    return password_hash.verify(plain_password,hashed_password)

def create_access_token(user_id:int):
    expire = datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub":str(user_id),
        "exp":expire
    }
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)

def decode_access_token(token:str):
    return jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)




