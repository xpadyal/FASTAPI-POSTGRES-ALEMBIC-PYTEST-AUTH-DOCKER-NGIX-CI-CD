from sqlalchemy import Column, Integer, String, Text, Boolean, TIMESTAMP, func, ForeignKey
from src.db import Base 
from sqlalchemy.orm import relationship

class Post(Base):
    __tablename__ = "posts"  # Must match your existing table name

    id = Column(Integer, primary_key=True, index=True)  # auto-incremented by sequence
    title = Column(String(255), nullable=False)         # character varying(255)
    content = Column(Text, nullable=False)             # text type
    published = Column(Boolean, default=False)         # default false
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    owner = relationship("User", back_populates="posts")

class User(Base):
    __tablename__ = "users"

    email = Column(String(255) , nullable=False, unique=True)
    name =  Column(String(255) , nullable=False)
    password = Column(String, nullable=False)
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    posts = relationship("Post", back_populates="owner")


