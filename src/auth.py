from fastapi import APIRouter, Response, status ,HTTPException, Depends
from sqlalchemy.orm import Session
from src.db import get_db
from src.schema import Login, Token
from src.model import User
from src.utility import verify
from src.oauth import create_access_token
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

app = APIRouter(tags=['Auth'])



@app.post("/login", response_model=Token)
def login(userinput:OAuth2PasswordRequestForm = Depends(), db:Session =Depends(get_db) ):
    user = db.query(User).filter(User.email== userinput.username).first()

    if not user:
        raise HTTPException(status_code=404, detail='Invalid Credens')
    
    if not verify(userinput.password,user.password):
        raise HTTPException(status_code=404, detail="Inavlid creds")
    
    access_token = create_access_token(data={"user_id":user.id})
    return {"access_token": access_token, "token_type":"Bearer"}
    
   





