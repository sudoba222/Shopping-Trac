from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url='postgresql://postgres:rahmon@localhost:5432/sudoba'
engine = create_engine(db_url)
session=sessionmaker(autocommit=False, autoflush=False, bind=engine)