import pytest
from httpx import AsyncClient, ASGITransport
from main import app, SessionLocal, User # Import your DB tools

# This ensures the database has an admin before tests start
@pytest.fixture(autouse=True)
def setup_database():
    db = SessionLocal()
    # Check if admin exists, if not, create it
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        db.add(User(username="admin", email="admin@test.com", password="admin123", role="admin"))
        db.commit()
    db.close()

@pytest.mark.asyncio
async def test_login_success():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/login", json={
            "username": "admin",
            "password": "admin123"
        })
    # This should now be 200 because our fixture created the admin
    assert response.status_code == 200
    assert response.json()["role"] == "admin"

@pytest.mark.asyncio
async def test_get_tickets():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/tickets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)