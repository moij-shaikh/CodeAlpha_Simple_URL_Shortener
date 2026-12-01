import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase , sessionmaker, Mapped , mapped_column

load_dotenv()
db_url=os.getenv('DATABASE_URL')
engine=create_engine(db_url)

class Base(DeclarativeBase):
    pass

class Urls(Base):
    __tablename__='urls'
    id:Mapped[int]=mapped_column(primary_key=True)
    original_url:Mapped[str]
    short_code:Mapped[str]
    
Base.metadata.create_all(engine)
local_session=sessionmaker(bind=engine)
db=local_session()