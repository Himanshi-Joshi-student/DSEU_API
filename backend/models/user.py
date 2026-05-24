from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime
from models.role import Role


class User(BaseModel):
    name: str
    email: EmailStr
    role: Role
    password:str
    campus_id: str
    is_active: bool
    last_login: datetime
    # created_by: str
    created_at: datetime
    updated_at: datetime


