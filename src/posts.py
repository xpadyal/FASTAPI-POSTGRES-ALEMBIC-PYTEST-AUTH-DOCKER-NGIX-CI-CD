from fastapi import APIRouter, Response, status ,HTTPException, Depends, Header
from src.schema import PostItem, PostItemResponse,TokenData
from typing import List
from src.model import Post
from src.db import get_db
from sqlalchemy.orm import Session
from src.oauth import get_current_user

app = APIRouter(tags=['Posts'])

@app.get("/posts" , response_model=List[PostItemResponse])
def get_post(db: Session= Depends(get_db)):
    
    posts = db.query(Post).all()
    return posts

@app.post("/create" , status_code=201, response_description="Successfully created post" ,response_model=PostItemResponse)
def create_post(post:PostItem , db:Session = Depends(get_db),user_id: TokenData = Depends(get_current_user)):
    new_post = Post(
        title=post.title,
        content=post.content,
        published=post.published,
        owner_id=int(user_id.id)
        
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@app.get("/posts/{id}")
def get_post_by_id(id: int, db: Session = Depends(get_db), user_id: TokenData = Depends(get_current_user)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="id not found")
    
    return post


@app.delete("/posts/{id}" , status_code=204)
def delete_post(id: int, db: Session = Depends(get_db), user_id: TokenData = Depends(get_current_user)):
        post = db.query(Post).filter(Post.id==id).first()
        if not post:
            raise HTTPException(status_code=404)
        
        db.delete(post)
        db.commit()

        return Response(status_code=204)
    
@app.put("/posts/{id}", status_code=status.HTTP_201_CREATED)
def update_post(id: int, updated_post: PostItem, db: Session = Depends(get_db), user_id: TokenData = Depends(get_current_user)):
    post = db.query(Post).filter(Post.id==id).first()
    if not post:
        raise HTTPException(status_code=404)
    
    for key, value in updated_post.model_dump().items():
        setattr(post, key, value)
    db.commit()           # save changes
    db.refresh(post)


    return post