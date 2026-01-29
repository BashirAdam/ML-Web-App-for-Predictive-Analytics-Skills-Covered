"""Unit tests for API routes."""

import pytest
from fastapi.testclient import TestClient
from pathlib import Path
import sys

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.main import app


client = TestClient(app)


class TestHealthCheck:
    """Test health check endpoint."""
    
    def test_health_check(self):
        """Test health check."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data


class TestPredictEndpoint:
    """Test prediction endpoint."""
    
    def test_valid_prediction(self):
        """Test valid prediction request."""
        payload = {
            "location": "San Francisco",
            "years_experience": 5,
            "tech_stack": "Python/JavaScript",
            "industry": "Web Development",
            "company_size": "Large",
            "remote": True,
            "education_level": "Bachelor"
        }
        response = client.post("/api/predict", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "predicted_salary" in data
        assert "min_estimate" in data
        assert "max_estimate" in data
        assert data["predicted_salary"] > 0
    
    def test_invalid_location(self):
        """Test invalid location."""
        payload = {
            "location": "InvalidCity",
            "years_experience": 5,
            "tech_stack": "Python/JavaScript",
            "industry": "Web Development",
            "company_size": "Large",
            "remote": True,
            "education_level": "Bachelor"
        }
        response = client.post("/api/predict", json=payload)
        assert response.status_code == 422  # Validation error
    
    def test_invalid_experience(self):
        """Test invalid experience."""
        payload = {
            "location": "San Francisco",
            "years_experience": -1,
            "tech_stack": "Python/JavaScript",
            "industry": "Web Development",
            "company_size": "Large",
            "remote": True,
            "education_level": "Bachelor"
        }
        response = client.post("/api/predict", json=payload)
        assert response.status_code == 422


class TestFeaturesEndpoint:
    """Test features endpoint."""
    
    def test_get_features(self):
        """Test getting feature values."""
        response = client.get("/api/features")
        assert response.status_code == 200
        data = response.json()
        assert "locations" in data
        assert "tech_stacks" in data
        assert "industries" in data
        assert "company_sizes" in data
        assert len(data["locations"]) > 0


class TestAPIInfo:
    """Test API info endpoint."""
    
    def test_get_info(self):
        """Test getting API info."""
        response = client.get("/api/info")
        assert response.status_code == 200
        data = response.json()
        assert "title" in data
        assert "version" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
