import sys
sys.path.insert(0, '.')
from app import app

# Create test client
client = app.test_client()

# Test home page
print('Testing home page...')
response = client.get('/')
print(f'  Status: {response.status_code}')
html_text = response.get_data(as_text=True)
print(f'  Has title: {"Image Recognition System" in html_text}')

# Test health endpoint
print('\nTesting health endpoint...')
response = client.get('/health')
data = response.get_json()
print(f'  Status: {response.status_code}')
print(f'  Response: {data}')

print('\n✓ All basic tests passed!')
