from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class UserProfileSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age: Optional[int]

class UserProfileLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    phone_number: Optional[str]
    age: Optional[int]
    date_registered: date