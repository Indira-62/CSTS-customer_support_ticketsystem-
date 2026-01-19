from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import Column, Integer, String, Text, create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase
from contextlib import asynccontextmanager

# 1. Modern SQLAlchemy 2.0 Base Style
class Base(DeclarativeBase):
    pass

engine = create_engine("sqlite:///./tickets.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String)
    password = Column(String)
    role = Column(String, default="user")

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(Text)
    priority = Column(String, default="Low")
    status = Column(String, default="Open")
    assigned_to = Column(String, default="Unassigned")
    solution = Column(Text, default="Pending")
    created_by = Column(String)

Base.metadata.create_all(bind=engine)

# 2. Modern Lifespan instead of @app.on_event("startup")
@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs when the server starts
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.username == "admin").first():
            db.add(User(username="admin", email="admin@system.com", password="admin123", role="admin"))
        for i in range(1, 11):
            u_name = f"staff{i}"
            if not db.query(User).filter(User.username == u_name).first():
                db.add(User(username=u_name, email=f"{u_name}@system.com", password=f"{u_name}123", role="staff"))
        db.commit()
    finally:
        db.close()
    yield
    # This runs when the server stops (cleanup)

app = FastAPI(lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

# --- ENDPOINTS REMAIN THE SAME BUT CLEANER ---

@app.get("/tickets")
async def get_tickets(db: Session = Depends(get_db)):
    return db.query(Ticket).all()

@app.post("/register")
async def register(data: dict, db: Session = Depends(get_db)):
    db.add(User(username=data['username'], email=data['email'], password=data['password'], role="user"))
    db.commit()
    return {"status": "success"}

@app.post("/login")
async def login(data: dict, db: Session = Depends(get_db)):
    u = db.query(User).filter(User.username == data['username'], User.password == data['password']).first()
    if not u: raise HTTPException(status_code=401)
    return {"username": u.username, "role": u.role}

@app.post("/tickets")
async def create_ticket(t: dict, db: Session = Depends(get_db)):
    db.add(Ticket(title=t['title'], description=t['description'], priority=t['priority'], created_by=t['user']))
    db.commit()
    return {"status": "success"}

@app.put("/admin_update/{tid}")
async def admin_update(tid: int, data: dict, db: Session = Depends(get_db)):
    tk = db.query(Ticket).filter(Ticket.id == tid).first()
    if tk:
        tk.assigned_to = data['staff']
        tk.priority = data['priority']
        db.commit()
    return {"status": "success"}

@app.put("/solve/{tid}")
async def solve(tid: int, data: dict, db: Session = Depends(get_db)):
    tk = db.query(Ticket).filter(Ticket.id == tid).first()
    if tk: 
        tk.solution = data['solution']
        tk.status = "Resolved"
        db.commit()
    return {"status": "success"}