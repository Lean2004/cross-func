from constants import BEARER_URL

def test_login_bearer_token(api_client):
    """Test Case 5 - Login with a bearer token"""
    
    token = "test_token"

    response = api_client.get(
        BEARER_URL,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200