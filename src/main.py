from fastapi import FastAPI
from src.db import SessionLocal,Base,engine
from sqlalchemy import text
from . import users, auth
from . import posts



app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(users.app)
app.include_router(posts.app)
app.include_router(auth.app)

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





