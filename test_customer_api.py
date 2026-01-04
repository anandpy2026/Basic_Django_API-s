import os
import django
from django.test import TestCase, Client
from django.urls import reverse

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from customers.models import Customer

def test_customer_api():
    client = Client()

    # Test 1: GET /api/customers/ - should be empty
    response = client.get('/api/customers/')
    print("Test 1 - GET /api/customers/:")
    print(f"Status: {response.status_code}")
    print(f"Data: {response.json()}")
    assert response.status_code == 200
    assert response.json() == []
    print("PASS\n")

    # Test 2: POST /api/customers/ - create customer
    data = {
        "name": "Alice Smith",
        "email": "alice@example.com",
        "phone_no": "+1112223333",
        "address": "789 Oak St",
        "role": "Customer"
    }
    response = client.post('/api/customers/', data, content_type='application/json')
    print("Test 2 - POST /api/customers/:")
    print(f"Status: {response.status_code}")
    print(f"Data: {response.json()}")
    assert response.status_code == 201
    customer_id = response.json()['id']
    print(f"Created customer with ID: {customer_id}")
    print("PASS\n")

    # Test 3: GET /api/customers/ - should have one customer
    response = client.get('/api/customers/')
    print("Test 3 - GET /api/customers/ after create:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]['name'] == "Alice Smith"
    print("PASS\n")

    # Test 4: GET /api/customers/{id}/ - retrieve specific customer
    response = client.get(f'/api/customers/{customer_id}/')
    print(f"Test 4 - GET /api/customers/{customer_id}/:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data['name'] == "Alice Smith"
    print("PASS\n")

    # Test 5: PUT /api/customers/{id}/ - update customer
    update_data = {
        "name": "Bob Johnson",
        "email": "bob@example.com",
        "phone_no": "+4445556666",
        "address": "101 Pine St",
        "role": "Premium Customer"
    }
    response = client.put(f'/api/customers/{customer_id}/', update_data, content_type='application/json')
    print(f"Test 5 - PUT /api/customers/{customer_id}/:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data['name'] == "Bob Johnson"
    print("PASS\n")

    # Test 6: DELETE /api/customers/{id}/ - delete customer
    response = client.delete(f'/api/customers/{customer_id}/')
    print(f"Test 6 - DELETE /api/customers/{customer_id}/:")
    print(f"Status: {response.status_code}")
    assert response.status_code == 204
    print("PASS\n")

    # Test 7: GET /api/customers/ - should be empty again
    response = client.get('/api/customers/')
    print("Test 7 - GET /api/customers/ after delete:")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Data: {data}")
    assert response.status_code == 200
    assert data == []
    print("PASS\n")

    print("All customer API tests passed!")

if __name__ == '__main__':
    test_customer_api()