from pydantic import BaseModel , Field, EmailStr
from typing import Optional
from datetime import datetime


class PostItem(BaseModel):
    title: str
    content:str
    published:bool = Field(default=False)
    rating: Optional[int] = None

class PostItemResponse(BaseModel):
    id: int
    title: str
    content:str
    published:bool = Field(default=False)
    rating: Optional[int] = None
    success: str = Field(default=True)
    owner_id: int
    class Config:
        orm_mode =True

class Users(BaseModel):
    name:str
    password:str
    email: EmailStr

class UserResponse(BaseModel):
    name: str
    email: str

    class Config:
        orm_mode = True

class Login(BaseModel):
    email:EmailStr
    password: str

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[int] = None
  

