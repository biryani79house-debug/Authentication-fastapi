from sqlalchemy import Column, Integer, String, Boolean, DateTime
from config import Base
import datetime

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True)
    username = Column(String)
    hashed_password = Column(String)
    email = Column(String)
    phone_number = Column(Integer)

    first_name = Column(String)
    last_name = Column(String)

    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime)


