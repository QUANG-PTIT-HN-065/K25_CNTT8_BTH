from sqlalchemy import Column, Integer, String
from database import Base
from pydantic import BaseModel, EmailStr


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone = Column(String(15), unique=True, nullable=False)


class StudentCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    phone: str


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str

    model_config = {"from_attributes": True}

class StudentUpdate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    phone: str