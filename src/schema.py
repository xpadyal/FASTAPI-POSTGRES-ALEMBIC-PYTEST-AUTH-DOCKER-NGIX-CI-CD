from pydantic import BaseModel , Field, EmailStr
from typing import Optional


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

