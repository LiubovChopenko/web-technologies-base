from pydantic import BaseModel

class UserProfile(BaseModel):
    name: str
    email: str
    bio: str
    role: str
