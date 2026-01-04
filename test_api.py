import os
import django
from django.test import TestCase, Client
from django.urls import reverse

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from users.models import User

def test_user_api():
    client = Client()

    # Test 1: GET /api/users/ - should be empty
    response = client.get('/api/users/')
    print("Test 1 - GET /api/users/:")
    print(f"Status: {response.status_code}")
    print(f"Data: {response.json()}")
    assert response.status_code == 200
    assert response.json() == []
    print("PASS\n")

    # Test 2: POST /api/users/ - create user
    data = {
        "name": "John Doe",
        "email": "john@example.com",
        "phone_no": "+1234567890",
        "address": "123 Main St",
        "role": "Admin"
    }
    response = client.post('/api/users/', data, content_type='application/json')
    print("Test 2 - POST /api/users/:")
    print(f"Status: {response.status_code}")
    print(f"Data: {response.json()}")
    assert response.status_code == 201
    user_id = response.json()['id']
    print(f"Created user with ID: {user_id}")
    print("PASS\n")

    # Test 3: GET /api/users/ - should have one user
    response = client.get('/api/users/')
    print("Test 3 - GET /api/users/ after create:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]['name'] == "John Doe"
    print("PASS\n")

    # Test 4: GET /api/users/{id}/ - retrieve specific user
    response = client.get(f'/api/users/{user_id}/')
    print(f"Test 4 - GET /api/users/{user_id}/:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data['name'] == "John Doe"
    print("PASS\n")

    # Test 5: PUT /api/users/{id}/ - update user
    update_data = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "phone_no": "+0987654321",
        "address": "456 Elm St",
        "role": "User"
    }
    response = client.put(f'/api/users/{user_id}/', update_data, content_type='application/json')
    print(f"Test 5 - PUT /api/users/{user_id}/:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data['name'] == "Jane Doe"
    print("PASS\n")

    # Test 6: DELETE /api/users/{id}/ - delete user
    response = client.delete(f'/api/users/{user_id}/')
    print(f"Test 6 - DELETE /api/users/{user_id}/:")
    print(f"Status: {response.status_code}")
    assert response.status_code == 204
    print("PASS\n")

    # Test 7: GET /api/users/ - should be empty again
    response = client.get('/api/users/')
    print("Test 7 - GET /api/users/ after delete:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data == []
    print("PASS\n")

    print("All tests passed!")

if __name__ == '__main__':
    test_user_api()