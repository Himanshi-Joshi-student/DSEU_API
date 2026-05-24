from models import user
from pydantic import BaseModel
from datetime import datetime 
class Campus(BaseModel):
    name: str
    code: str
    address: str
    city: str
    contact_person: str
    contactphone: int
    # admin_user_id: str #ObjectId of the admin user as Campus admin reference
    is_active: bool
    created_at: datetime