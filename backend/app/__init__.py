"""FastAPI application initialization."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

import config
from app import routes, utils
from app.ml_handler import init_ml_handler


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    
    # Setup logging
    utils.setup_logging()
    logger = logging.getLogger(__name__)
    
    # Check model files
    try:
        utils.check_model_files()
    except FileNotFoundError as e:
        logger.error(f"Model files missing: {e}")
        raise
    
    # Create FastAPI app
    app = FastAPI(
        title=config.API_TITLE,
        description=config.API_DESCRIPTION,
        version=config.API_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json"
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Initialize ML handler
    try:
        init_ml_handler(config.MODEL_PATH, config.FEATURE_ENGINEER_PATH)
        logger.info("ML handler initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize ML handler: {e}")
        raise
    
    # Include routes
    app.include_router(routes.router)
    
    # Startup event
    @app.on_event("startup")
    async def startup():
        logger.info(f"Starting {config.API_TITLE} v{config.API_VERSION}")
    
    # Shutdown event
    @app.on_event("shutdown")
    async def shutdown():
        logger.info("Shutting down API")
    
    return app


app = create_app()
