from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str

class UserLogin(BaseModel):
    email: str
    password: str

class TicketCreate(BaseModel):
    title: str
    description: str
    customer_id: int

class TicketUpdate(BaseModel):
    response: str
    status: str