import pytest
import requests

from constants import BASE_URL, Endpoints
from models import Pet
from utils import random_pet_name


@pytest.fixture(scope="session")
def api_client():
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


@pytest.fixture
def generated_pet() -> Pet:
    return Pet(name=random_pet_name())


@pytest.fixture
def created_pet_ids(api_client):
    """Push every created pet's id here - it gets deleted automatically after the test."""
    ids = []
    yield ids
    for pet_id in ids:
        api_client.delete(f"{BASE_URL}{Endpoints.PET_BY_ID.format(id=pet_id)}")
    ids.clear()
