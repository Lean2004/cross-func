from constants import BASE_URL, Endpoints
from models import Pet, to_json_dict
from utils import random_alphabetic_string


def test_get_pet_by_id(api_client, generated_pet, created_pet_ids):
    """Test Case 2 - Get a Pet by ID"""

    response = api_client.post(f"{BASE_URL}{Endpoints.PET}", json=to_json_dict(generated_pet))
    assert response.status_code == 200
    
    created_pet = Pet(**response.json())
    created_pet_ids.append(created_pet.id)


    get_response = api_client.get(
        f"{BASE_URL}{Endpoints.PET_BY_ID.format(id=created_pet.id)}")

    retrieved_pet = Pet(**get_response.json())

    assert get_response.status_code == 200
    assert retrieved_pet.name == generated_pet.name


def test_get_pet_by_invalid_id(api_client):
    """Test Case 4 - Get a Pet by an Invalid ID"""

    invalid_id = random_alphabetic_string()

    get_response = api_client.get(
        f"{BASE_URL}{Endpoints.PET_BY_ID.format(id=invalid_id)}")

    assert get_response.status_code == 400

    # Note: this will fail - the documentation says 400, the real API returns 404 (DEFECT-001).
    # Don't skip it; the failure is the point.
