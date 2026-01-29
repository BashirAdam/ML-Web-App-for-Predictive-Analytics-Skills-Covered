"""API routes for the salary predictor."""

from fastapi import APIRouter, HTTPException, status
from typing import List
import logging

from app.models import (
    PredictionRequest, PredictionResponse,
    FeatureValuesResponse, BatchPredictionRequest,
    BatchPredictionResponse, HealthCheckResponse
)
from app.ml_handler import get_ml_handler
import config

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/", response_model=HealthCheckResponse, tags=["Health"])
async def health_check():
    """Health check endpoint."""
    try:
        handler = get_ml_handler()
        model_info = handler.get_model_info()
    except:
        model_info = {"model_loaded": False}
    
    return HealthCheckResponse(
        status="healthy",
        model_loaded=model_info.get("model_loaded", False),
        version=config.API_VERSION
    )


@router.post(
    "/api/predict",
    response_model=PredictionResponse,
    tags=["Predictions"],
    summary="Predict salary",
    description="Predict tech job salary based on features"
)
async def predict(request: PredictionRequest):
    """Predict salary for a single record."""
    try:
        handler = get_ml_handler()
        
        # Convert request to dict
        features_dict = {
            'location': request.location.value,
            'years_experience': request.years_experience,
            'tech_stack': request.tech_stack.value,
            'industry': request.industry.value,
            'company_size': request.company_size.value,
            'remote': request.remote,
            'education_level': request.education_level.value
        }
        
        # Get prediction
        result = handler.predict(features_dict)
        
        return PredictionResponse(**result)
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction failed"
        )


@router.post(
    "/api/batch-predict",
    response_model=BatchPredictionResponse,
    tags=["Predictions"],
    summary="Batch predict salaries",
    description="Predict salaries for multiple records"
)
async def batch_predict(request: BatchPredictionRequest):
    """Predict salaries for multiple records."""
    try:
        handler = get_ml_handler()
        
        # Convert requests to dicts
        features_list = []
        for pred_req in request.predictions:
            features_dict = {
                'location': pred_req.location.value,
                'years_experience': pred_req.years_experience,
                'tech_stack': pred_req.tech_stack.value,
                'industry': pred_req.industry.value,
                'company_size': pred_req.company_size.value,
                'remote': pred_req.remote,
                'education_level': pred_req.education_level.value
            }
            features_list.append(features_dict)
        
        # Get predictions
        results = handler.batch_predict(features_list)
        
        predictions = [PredictionResponse(**result) for result in results]
        
        return BatchPredictionResponse(
            predictions=predictions,
            count=len(predictions)
        )
    
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Batch prediction failed"
        )


@router.get(
    "/api/features",
    response_model=FeatureValuesResponse,
    tags=["Features"],
    summary="Get feature values",
    description="Get all valid feature values for predictions"
)
async def get_features():
    """Get available feature values."""
    return FeatureValuesResponse(
        locations=[loc.value for loc in config.VALID_LOCATIONS],
        tech_stacks=[stack for stack in config.VALID_TECH_STACKS],
        industries=[ind for ind in config.VALID_INDUSTRIES],
        company_sizes=[size for size in config.VALID_COMPANY_SIZES],
        education_levels=[edu for edu in config.VALID_EDUCATION_LEVELS]
    )


@router.get(
    "/api/info",
    tags=["Info"],
    summary="Get API information"
)
async def get_api_info():
    """Get API information."""
    return {
        "title": config.API_TITLE,
        "version": config.API_VERSION,
        "description": config.API_DESCRIPTION
    }
