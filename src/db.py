from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "postgresql+psycopg2://sahilpadyal:Goku%40ssj2@localhost:5432/myapp_db"


engine = create_engine(DATABASE_URL ,echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    
    try:
        yield db
        
        
    finally:
        db.close()


