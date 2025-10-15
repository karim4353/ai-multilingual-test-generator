from fastapi.testclient import TestClient
from service.main import app

def test_generate_endpoint():
    client = TestClient(app)
    r = client.post('/generate', json={'text':'As a buyer, I want to save items to my wishlist so I can purchase later','lang':'en'})
    assert r.status_code == 200
    j = r.json()
    assert 'testcases' in j
