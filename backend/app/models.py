"""Pydantic models for request/response validation."""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from enum import Enum


class LocationEnum(str, Enum):
    """Valid locations."""
    SF = "San Francisco"
    NY = "New York"
    SEATTLE = "Seattle"
    AUSTIN = "Austin"
    BOSTON = "Boston"
    DENVER = "Denver"
    TORONTO = "Toronto"
    LONDON = "London"
    BERLIN = "Berlin"
    BANGALORE = "Bangalore"


class TechStackEnum(str, Enum):
    """Valid tech stacks."""
    PYTHON_JS = "Python/JavaScript"
    JAVA_CPP = "Java/C++"
    GO_RUST = "Go/Rust"
    CSHARP_DOTNET = "C#/.NET"
    RUBY_RAILS = "Ruby/Rails"
    SCALA_SPARK = "Scala/Spark"


class IndustryEnum(str, Enum):
    """Valid industries."""
    WEB = "Web Development"
    DATA_SCIENCE = "Data Science"
    DEVOPS = "DevOps"
    MOBILE = "Mobile"
    ML = "Machine Learning"
    CLOUD = "Cloud Infrastructure"


class CompanySizeEnum(str, Enum):
    """Valid company sizes."""
    STARTUP = "Startup"
    SME = "SME"
    LARGE = "Large"
    ENTERPRISE = "Enterprise"


class EducationEnum(str, Enum):
    """Valid education levels."""
    BACHELOR = "Bachelor"
    MASTER = "Master"
    PHD = "PhD"
    BOOTCAMP = "Bootcamp"


class PredictionRequest(BaseModel):
    """Request model for salary prediction."""
    location: LocationEnum = Field(..., description="Job location")
    years_experience: int = Field(
        ..., 
        ge=0, 
        le=50,
        description="Years of professional experience"
    )
    tech_stack: TechStackEnum = Field(..., description="Primary tech stack")
    industry: IndustryEnum = Field(..., description="Industry sector")
    company_size: CompanySizeEnum = Field(..., description="Company size")
    remote: bool = Field(default=False, description="Whether job is remote")
    education_level: EducationEnum = Field(..., description="Education level")
    
    class Config:
        json_schema_extra = {
            "example": {
                "location": "San Francisco",
                "years_experience": 5,
                "tech_stack": "Python/JavaScript",
                "industry": "Web Development",
                "company_size": "Large",
                "remote": True,
                "education_level": "Bachelor"
            }
        }


class PredictionResponse(BaseModel):
    """Response model for salary prediction."""
    predicted_salary: float = Field(..., description="Predicted annual salary")
    min_estimate: float = Field(..., description="Lower bound estimate")
    max_estimate: float = Field(..., description="Upper bound estimate")
    model_version: str = Field(..., description="Model version used")
    confidence_score: float = Field(
        ..., 
        ge=0, 
        le=1,
        description="Prediction confidence score"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "predicted_salary": 145000,
                "min_estimate": 130000,
                "max_estimate": 160000,
                "model_version": "1.0",
                "confidence_score": 0.85
            }
        }


class FeatureValuesResponse(BaseModel):
    """Response model for available feature values."""
    locations: List[str] = Field(..., description="Available locations")
    tech_stacks: List[str] = Field(..., description="Available tech stacks")
    industries: List[str] = Field(..., description="Available industries")
    company_sizes: List[str] = Field(..., description="Available company sizes")
    education_levels: List[str] = Field(..., description="Available education levels")


class BatchPredictionRequest(BaseModel):
    """Request model for batch predictions."""
    predictions: List[PredictionRequest] = Field(..., min_items=1, max_items=100)


class BatchPredictionResponse(BaseModel):
    """Response model for batch predictions."""
    predictions: List[PredictionResponse] = Field(...)
    count: int = Field(..., description="Number of predictions")


class HealthCheckResponse(BaseModel):
    """Response model for health check."""
    status: str = Field(..., description="API status")
    model_loaded: bool = Field(..., description="Whether model is loaded")
    version: str = Field(..., description="API version")


class ErrorResponse(BaseModel):
    """Response model for errors."""
    error: str = Field(..., description="Error message")
    status_code: int = Field(..., description="HTTP status code")
