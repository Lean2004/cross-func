from constants import BASE_URL, Endpoints
from models import Category, Pet, to_json_dict
from utils import random_pet_name


def test_update_pet(api_client, generated_pet, created_pet_ids):
    """Test Case 3 - Update a Pet"""

    response = api_client.post(
        f"{BASE_URL}{Endpoints.PET}",
        json=to_json_dict(generated_pet)
    )
    
    assert response.status_code == 200



    created_pet = Pet(**response.json())
    created_pet_ids.append(created_pet.id)
        
    updated_category = Category(
        id=None,
        name=random_pet_name()
    )

    generated_pet.id = created_pet.id
    generated_pet.category = updated_category

    update_response = api_client.put(
        f"{BASE_URL}{Endpoints.PET}",
        json=to_json_dict(generated_pet)
    )

    updated_pet = Pet(**update_response.json())

    assert update_response.status_code == 200
    assert updated_pet.category["name"] == updated_category.name

    get_response = api_client.get(
        f"{BASE_URL}{Endpoints.PET_BY_ID.format(id=created_pet.id)}"
    )

    retrieved_pet = Pet(**get_response.json())
    
    assert get_response.status_code == 200
    assert retrieved_pet.category["name"] == updated_category.name