from constants import BASE_URL, Endpoints, ALLOW_METHODS_HEADER
from models import Pet, to_json_dict


def test_create_pet(api_client, generated_pet, created_pet_ids):
    """Test Case 1 - Create a Pet"""

    response = api_client.post(f"{BASE_URL}{Endpoints.PET}", json=to_json_dict(generated_pet))

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert "DELETE" in response.headers[ALLOW_METHODS_HEADER]


    created_pet = Pet(**response.json())
    created_pet_ids.append(created_pet.id)

    assert created_pet.name == generated_pet.name