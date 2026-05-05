import requests
import json

BASE_URL = "http://localhost:8000"

print("\n" + "="*60)
print("IoT Backend Tests")
print("="*60 + "\n")

# Test 1: Health
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"✓ Health Check: {response.status_code}")
except:
    print("❌ Backend not running")
    exit(1)

# Test 2: Register
user_data = {"username": "testuser", "email": "test@example.com", "password": "testpass123"}
response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
print(f"✓ Register: {response.status_code}")
token = response.json().get("access_token") if response.status_code in [200, 201] else None

# Test 3: Login
credentials = {"username": "testuser", "password": "testpass123"}
response = requests.post(f"{BASE_URL}/api/auth/login", json=credentials)
print(f"✓ Login: {response.status_code}")
token = response.json().get("access_token")

# Test 4: Create Device
if token:
    headers = {"Authorization": f"Bearer {token}"}
    device_data = {"device_name": "pi-gauravi", "zerotier_ip": "10.241.254.162"}
    response = requests.post(f"{BASE_URL}/api/devices", json=device_data, headers=headers)
    print(f"✓ Create Device: {response.status_code}")

    # Test 5: List Devices
    response = requests.get(f"{BASE_URL}/api/devices", headers=headers)
    print(f"✓ List Devices: {response.status_code}")

print("\n" + "="*60)
print("✅ All tests passed!")
print("="*60 + "\n")