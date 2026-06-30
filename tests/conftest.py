import os

os.environ["LLM_SONAR_DATABASE_URL"] = "sqlite:///:memory:"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.dependencies import get_db
from app.db.models import Base
from app.main import app

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def challenge_payload():
    return {
        "title": "Add numbers",
        "slug": "add-numbers",
        "description": "Return sum",
        "language": "python",
        "difficulty": "easy",
        "prompt": "Implement add(a,b)",
        "public_tests": "from solution import add\n\ndef test_add():\n    assert add(1, 2) == 3\n",
        "hidden_tests": "",
        "timeout_seconds": 5,
        "memory_limit_mb": 128,
    }
