from pydantic import BaseModel , EmailStr,Field,ConfigDict

class UserCreate(BaseModel):
    email:EmailStr
    password:str=Field(min_length=8)

class UserResponse(BaseModel):
    id:int
    email:EmailStr

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenResponse(BaseModel):
    id:int
    title:str
    description:str | None
    priority:int
    completed:bool
    user_id:int
    model_config=ConfigDict(from_attributes=True) # to convert object data from table covert to dict format 