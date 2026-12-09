
from sqlalchemy import create_engine, Column, Integer,String
from database import Base

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True)
    roll = Column(String(6), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    mobile = Column(String(11), unique=True, nullable=False)
