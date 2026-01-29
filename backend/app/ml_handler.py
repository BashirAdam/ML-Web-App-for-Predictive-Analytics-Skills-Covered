"""ML model handler for predictions."""

import joblib
import numpy as np
from pathlib import Path
from typing import Optional, Dict
import logging

logger = logging.getLogger(__name__)


class MLHandler:
    """Handle ML model loading and predictions."""
    
    def __init__(self, model_path: Path, feature_engineer_path: Path):
        """Initialize ML handler."""
        self.model = None
        self.feature_engineer = None
        self.model_loaded = False
        self.model_version = "1.0"
        
        try:
            self.model = joblib.load(model_path)
            self.feature_engineer = joblib.load(feature_engineer_path)
            self.model_loaded = True
            logger.info(f"Model loaded successfully from {model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def predict(self, features: Dict) -> Dict:
        """Make a prediction."""
        if not self.model_loaded:
            raise ValueError("Model not loaded")
        
        try:
            # Encode features
            X = self.feature_engineer.encode_single_sample(features)
            
            # Make prediction
            prediction = self.model.predict(X.reshape(1, -1))[0]
            
            # Clamp prediction to reasonable bounds
            prediction = max(30000, min(300000, prediction))
            
            # Estimate confidence interval (±10%)
            margin = prediction * 0.10
            
            return {
                "predicted_salary": float(prediction),
                "min_estimate": float(prediction - margin),
                "max_estimate": float(prediction + margin),
                "model_version": self.model_version,
                "confidence_score": 0.85  # Placeholder
            }
        except Exception as e:
            logger.error(f"Prediction error: {e}")
            raise
    
    def batch_predict(self, features_list: list) -> list:
        """Make batch predictions."""
        predictions = []
        for features in features_list:
            pred = self.predict(features)
            predictions.append(pred)
        return predictions
    
    def get_model_info(self) -> Dict:
        """Get model information."""
        return {
            "model_type": type(self.model).__name__,
            "model_version": self.model_version,
            "model_loaded": self.model_loaded
        }


# Global model handler instance
_ml_handler: Optional[MLHandler] = None


def get_ml_handler() -> MLHandler:
    """Get the ML handler instance."""
    global _ml_handler
    if _ml_handler is None:
        raise RuntimeError("ML handler not initialized")
    return _ml_handler


def init_ml_handler(model_path: Path, feature_engineer_path: Path):
    """Initialize the ML handler."""
    global _ml_handler
    _ml_handler = MLHandler(model_path, feature_engineer_path)


if __name__ == "__main__":
    from pathlib import Path
    
    # Test
    model_dir = Path(__file__).parent.parent.parent / "ml_model" / "models"
    handler = MLHandler(
        model_dir / "salary_model.pkl",
        model_dir / "feature_engineer.pkl"
    )
    
    test_features = {
        'location': 'San Francisco',
        'years_experience': 5,
        'tech_stack': 'Python/JavaScript',
        'industry': 'Web Development',
        'company_size': 'Large',
        'remote': True,
        'education_level': 'Bachelor'
    }
    
    result = handler.predict(test_features)
    print(f"Prediction: ${result['predicted_salary']:,.0f}")
