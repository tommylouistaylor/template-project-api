"""Test the example endpoint"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestGetApiBase:
    """Test the get_api_base endpoint"""

    def test_get_api_base(self):
        """Assert the correct response"""
        response = client.get("/api/v1/example")

        assert response.status_code == 200
