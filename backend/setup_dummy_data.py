from database import SessionLocal, Base, engine
from models import User

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# Create default Admin and Staff
if not db.query(User).filter(User.email=="admin@company.com").first():
    admin = User(name="Admin", email="admin@company.com", password="admin123", role="admin")
    db.add(admin)

if not db.query(User).filter(User.email=="staff1@company.com").first():
    staff1 = User(name="Staff One", email="staff1@company.com", password="staff123", role="staff")
    db.add(staff1)

db.commit()
db.close()
print("Dummy admin and staff added!")