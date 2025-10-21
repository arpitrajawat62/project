import unittest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestAPI(unittest.TestCase):
    def test_root_endpoint(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Welcome", response.text)

    def test_data_endpoint_invalid(self):
        response = client.post("/data", json={"price": "not-a-number"})
        self.assertEqual(response.status_code, 422)  # validation error

if __name__ == "__main__":
    unittest.main()



