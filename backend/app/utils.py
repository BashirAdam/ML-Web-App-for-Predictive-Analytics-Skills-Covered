"""Utility functions."""

import logging
from pathlib import Path


def setup_logging():
    """Setup logging configuration."""
    import config
    
    # Create logs directory
    log_dir = config.LOG_FILE.parent
    log_dir.mkdir(exist_ok=True, parents=True)
    
    # Configure logging
    logging.basicConfig(
        level=config.LOG_LEVEL,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(config.LOG_FILE),
            logging.StreamHandler()
        ]
    )


def check_model_files():
    """Check if model files exist."""
    import config
    
    required_files = [
        config.MODEL_PATH,
        config.FEATURE_ENGINEER_PATH,
    ]
    
    missing_files = [f for f in required_files if not f.exists()]
    
    if missing_files:
        raise FileNotFoundError(
            f"Required model files not found: {missing_files}\n"
            f"Please run: python ml_model/src/train.py"
        )
