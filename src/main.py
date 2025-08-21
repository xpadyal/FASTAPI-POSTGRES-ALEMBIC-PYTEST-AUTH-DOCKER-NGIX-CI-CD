from fastapi import FastAPI, Response, status ,HTTPException, Depends
from src.schema import PostItem, PostItemResponse
from typing import List
import random
from src.db import SessionLocal,Base,engine
from src.model import Post
from sqlalchemy import text
from sqlalchemy.orm import Session





app = FastAPI()
Base.metadata.create_all(bind=engine)



# Dependency to get DB session
def get_db():
    db = SessionLocal()
    
    try:
        yield db
        
        
    finally:
        db.close()

my_posts = []

from . import users

app.include_router(users.app)

@app.on_event("startup")
def test_db_connection():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Database connection successful")
    except Exception as e:
        print("❌ Database connection failed:", e)
    finally:
        db.close()

@app.get("/")
def root():
    return{"message": "Hello World"}

@app.get("/posts" , response_model=List[PostItemResponse])
def get_post(db: Session= Depends(get_db)):
    
    posts = db.query(Post).all()
    return posts

@app.post("/create" , status_code=201, response_description="Successfully created post" ,response_model=PostItemResponse)
def create_post(post:PostItem , db:Session = Depends(get_db)):
    new_post = Post(
        title=post.title,
        content=post.content,
        published=post.published
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@app.get("/posts/{id}")
def get_post_by_id(id:int, db:Session=Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="id not found")
    
    return post


@app.delete("/posts/{id}" , status_code=204)
def delete_post(id:int, db: Session = Depends(get_db)):
        post = db.query(Post).filter(Post.id==id).first()
        if not post:
            raise HTTPException(status_code=404)
        
        db.delete(post)
        db.commit()

        return Response(status_code=204)
    
@app.put("/posts/{id}",status_code=status.HTTP_201_CREATED)
def update_post(id:int, updated_post:PostItem, db:Session= Depends(get_db)):
    post = db.query(Post).filter(Post.id==id).first()
    if not post:
        raise HTTPException(status_code=404)
    
    for key, value in updated_post.model_dump().items():
        setattr(post, key, value)
    db.commit()           # save changes
    db.refresh(post)


    return post



