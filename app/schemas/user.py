from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    email: EmailStr
    name: str | None = None
    address: str | None = None
    phone: str | None = None
    is_admin: bool = False

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: str | None = None
    address: str | None = None
    phone: str | None = None

class UserOut(UserBase):
    id: int
    class Config:
        from_attributes = True
