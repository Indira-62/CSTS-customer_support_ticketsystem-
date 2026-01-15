from sqlalchemy.orm import Session
from models import User, Ticket

# Users
def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user):
    db_user = User(name=user.name, email=user.email, password=user.password, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Tickets
def create_ticket(db: Session, ticket):
    db_ticket = Ticket(title=ticket.title, description=ticket.description, customer_id=ticket.customer_id)
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

def get_tickets_for_customer(db: Session, customer_id: int):
    return db.query(Ticket).filter(Ticket.customer_id == customer_id).all()

def get_tickets_for_staff(db: Session, staff_id: int):
    return db.query(Ticket).filter(Ticket.staff_id == staff_id).all()

def get_all_tickets(db: Session):
    return db.query(Ticket).all()

def assign_ticket(db: Session, ticket_id: int, staff_id: int):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    ticket.staff_id = staff_id
    ticket.status = "In Progress"
    db.commit()
    db.refresh(ticket)
    return ticket

def update_ticket(db: Session, ticket_id: int, response: str, status: str):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    ticket.response = response
    ticket.status = status
    db.commit()
    db.refresh(ticket)
    return ticket