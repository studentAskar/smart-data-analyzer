from sqlalchemy import Column, Integer, String, Float
from app.db import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    group = Column(String)
    grade = Column(Float)
