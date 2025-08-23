from sqlalchemy.exc import IntegrityError
from src.model import User
from src.schema import Users, UserResponse
from fastapi import APIRouter, Response, status ,HTTPException, Depends
from sqlalchemy.orm import Session
from src.utility import hash_pwd
from src.db import get_db

app =APIRouter(tags=['Users'])

@app.post("/users" , status_code=201, response_description="Successfully created user", response_model=UserResponse)
def create_user(user:Users , db:Session = Depends(get_db)):
    try:
        hash_pwds = hash_pwd(user.password)
        user.password = hash_pwds
        print(user.password)
        new_user = User(**user.model_dump())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    

@app.get("/user/{id}", response_model=UserResponse)
def get_user(id:int ,db:Session = Depends(get_db)):
    
    user = db.query(User).filter(User.id==id).first()
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=f"User not found") 

    return user
    

    



    
        
    
    