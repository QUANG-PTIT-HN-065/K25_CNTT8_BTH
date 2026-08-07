from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    phone: str


class StudentUpdate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    phone: str


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str

    model_config = {
        "from_attributes": True
    }