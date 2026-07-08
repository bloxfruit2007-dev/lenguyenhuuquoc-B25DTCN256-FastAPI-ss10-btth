from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base #phai cai lenh nay pip install sqlalchemy pymysql
url_database = "mysql+pymysql://root:123456@localhost:3306/ecommerce_db"
engine = create_engine(url_database)
sessionlocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)
base = declarative_base()
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()