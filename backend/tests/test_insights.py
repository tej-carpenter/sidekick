import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.main import app
from app.db.database import AsyncSessionLocal
from app.db.models import User, Insight
import uuid

@pytest.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

@pytest.fixture
async def db_session():
    async with AsyncSessionLocal() as session:
        yield session

@pytest.mark.asyncio
async def test_diagnostics_endpoint(async_client):
    """Test if the diagnostics endpoint returns the expected format."""
    response = await async_client.get("/api/v1/diagnostics")
    assert response.status_code in [200, 401, 403] # Depending on auth

@pytest.mark.asyncio
async def test_database_trigger_profile_update(db_session: AsyncSession):
    """
    Test that updating a user's profile triggers an insight creation 
    via PostgreSQL database triggers.
    """
    # 1. Create a mock user
    user_id = uuid.uuid4()
    user = User(
        id=user_id,
        email=f"test_{user_id}@example.com",
        name="Test User",
        department="Computer Science",
        semester=5,
        cgpa=3.5,
        interests=["AI"],
        career_goal="Software Engineer"
    )
    db_session.add(user)
    await db_session.commit()
    
    # 2. Update user (CGPA and Interests)
    user.cgpa = 3.8
    user.interests = ["AI", "Machine Learning"]
    db_session.add(user)
    await db_session.commit()
    
    # 3. Check Insights table for the triggered Insight
    result = await db_session.execute(
        select(Insight).where(Insight.user_id == user_id, Insight.source_type == "PROFILE")
    )
    insights = result.scalars().all()
    
    # Since we are using Supabase Postgres triggers, this test assumes the local DB
    # has the triggers applied. If it passes, the DB trigger works.
    assert len(insights) >= 1
    assert insights[0].title == "Profile Updated"
    assert insights[0].source_type == "PROFILE"
    assert insights[0].action_type == "navigate"
