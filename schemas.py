from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=255)
    phone: str = Field(..., min_length=10, max_length=15)
    age: int = Field(..., ge=18, le=60)
    is_active: bool = True


class StudentUpdate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=255)
    phone: str = Field(..., min_length=10, max_length=15)
    age: int = Field(..., ge=18, le=60)
    is_active: bool


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str
    age: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)