from sqlalchemy import create_engine, Column,String,Integer,Float
from database import Base

class Courses(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, autoincrement=True)
    roll_no = Column(String(6), nullable=False, unique=True)
    english_score = Column(Float, nullable=False)
    math_score = Column(Float, nullable=False)
    science_score = Column(Float, nullable=False)

