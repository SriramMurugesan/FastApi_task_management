from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.users import User
from app.schemas.users import UserCreate,UserResponse,Token
from app.security import hash_password,verify_password,create_access_token

router = APIRouter(prefix="/auth",tags="Auth")
@router.post("/register",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register_user(user:UserCreate,db:Session=Depends(get_db)):
    existing_use = db.query(User).filter(User.email==user.email).first
    if existing_use:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email ALready Registered"
        )
    new_user = User(
        email = user.email,
        hashed_password= hash_password(user.password)
    )
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email Already Registered"
        )
    return new_user
@router.post("/login",response_model=Token)
def login_user(
    form_data:OAuth2PasswordRequestForm=Depends(),
    db:Session=Depends(get_db)
):
    user = db.query(User).filter(User.email==form_data.username).first()
    if not user or verify_password(form_data.password,user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email or Password",
            headers = {"WWW-authentucate":"Bearer"}
        )
    access_token = create_access_token(user.id)
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }
