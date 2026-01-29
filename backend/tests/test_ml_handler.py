"""Tests for ML handler."""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "ml_model" / "src"))
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.ml_handler import MLHandler
import config


class TestMLHandler:
    """Test ML handler."""
    
    @pytest.fixture
    def ml_handler(self):
        """Create ML handler fixture."""
        try:
            handler = MLHandler(
                config.MODEL_PATH,
                config.FEATURE_ENGINEER_PATH
            )
            return handler
        except FileNotFoundError:
            pytest.skip("Model files not found")
    
    def test_model_loaded(self, ml_handler):
        """Test model is loaded."""
        assert ml_handler.model_loaded
        assert ml_handler.model is not None
        assert ml_handler.feature_engineer is not None
    
    def test_valid_prediction(self, ml_handler):
        """Test valid prediction."""
        features = {
            'location': 'San Francisco',
            'years_experience': 5,
            'tech_stack': 'Python/JavaScript',
            'industry': 'Web Development',
            'company_size': 'Large',
            'remote': True,
            'education_level': 'Bachelor'
        }
        result = ml_handler.predict(features)
        
        assert 'predicted_salary' in result
        assert result['predicted_salary'] > 0
        assert result['min_estimate'] < result['predicted_salary']
        assert result['max_estimate'] > result['predicted_salary']
    
    def test_batch_prediction(self, ml_handler):
        """Test batch prediction."""
        features_list = [
            {
                'location': 'San Francisco',
                'years_experience': 5,
                'tech_stack': 'Python/JavaScript',
                'industry': 'Web Development',
                'company_size': 'Large',
                'remote': True,
                'education_level': 'Bachelor'
            },
            {
                'location': 'New York',
                'years_experience': 3,
                'tech_stack': 'Java/C++',
                'industry': 'Data Science',
                'company_size': 'SME',
                'remote': False,
                'education_level': 'Master'
            }
        ]
        results = ml_handler.batch_predict(features_list)
        
        assert len(results) == 2
        for result in results:
            assert 'predicted_salary' in result
            assert result['predicted_salary'] > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
