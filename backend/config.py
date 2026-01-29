"""Configuration for the backend API."""

import os
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).parent
PROJECT_ROOT = BASE_DIR.parent
ML_MODEL_DIR = PROJECT_ROOT / "ml_model"
MODELS_DIR = ML_MODEL_DIR / "models"

# Model paths
MODEL_PATH = MODELS_DIR / "salary_model.pkl"
FEATURE_ENGINEER_PATH = MODELS_DIR / "feature_engineer.pkl"
FEATURE_NAMES_PATH = MODELS_DIR / "feature_names.pkl"

# API Configuration
API_TITLE = "Tech Salary Predictor API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "Predict tech job salaries based on experience, location, and tech stack"

# CORS Configuration
ALLOWED_ORIGINS = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = BASE_DIR / "logs" / "api.log"

# Feature metadata
VALID_LOCATIONS = [
    'San Francisco', 'New York', 'Seattle', 'Austin', 'Boston',
    'Denver', 'Toronto', 'London', 'Berlin', 'Bangalore'
]

VALID_TECH_STACKS = [
    'Python/JavaScript', 'Java/C++', 'Go/Rust', 'C#/.NET',
    'Ruby/Rails', 'Scala/Spark'
]

VALID_INDUSTRIES = [
    'Web Development', 'Data Science', 'DevOps', 'Mobile',
    'Machine Learning', 'Cloud Infrastructure'
]

VALID_COMPANY_SIZES = ['Startup', 'SME', 'Large', 'Enterprise']

VALID_EDUCATION_LEVELS = ['Bachelor', 'Master', 'PhD', 'Bootcamp']

# Model Configuration
MIN_EXPERIENCE = 0
MAX_EXPERIENCE = 50

# Prediction Configuration
SALARY_MIN = 30000
SALARY_MAX = 300000
