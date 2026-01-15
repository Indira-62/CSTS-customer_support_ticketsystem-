from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from crud import create_user, get_user_by_email, create_ticket, get_tickets_for_customer, get_tickets_for_staff, get_all_tickets, assign_ticket, update_ticket
from schemas import UserCreate, UserLogin, TicketCreate, TicketUpdate
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)
app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Registration
@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    if get_user_by_email(db, user.email):
        return {"error": "Email already registered"}
    return create_user(db, user)

# Login
@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)
    if not db_user or db_user.password != user.password:
        return {"error": "Invalid credentials"}
    return {"id": db_user.id, "name": db_user.name, "role": db_user.role}

# Create ticket (Customer)
@app.post("/ticket")
def raise_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return create_ticket(db, ticket)

# Get tickets for customer
@app.get("/tickets/customer/{customer_id}")
def tickets_customer(customer_id: int, db: Session = Depends(get_db)):
    return get_tickets_for_customer(db, customer_id)

# Get tickets for staff
@app.get("/tickets/staff/{staff_id}")
def tickets_staff(staff_id: int, db: Session = Depends(get_db)):
    return get_tickets_for_staff(db, staff_id)

# Get all tickets (Admin)
@app.get("/tickets")
def tickets_all(db: Session = Depends(get_db)):
    return get_all_tickets(db)

# Assign ticket (Admin)
@app.post("/tickets/assign")
def assign(ticket_id: int, staff_id: int, db: Session = Depends(get_db)):
    return assign_ticket(db, ticket_id, staff_id)

# Update ticket (Staff)
@app.post("/tickets/update")
def update(ticket_id: int, ticket: TicketUpdate, db: Session = Depends(get_db)):
    return update_ticket(db, ticket_id, ticket.response, ticket.status)