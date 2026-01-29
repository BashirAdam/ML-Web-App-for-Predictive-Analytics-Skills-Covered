# Backend API

FastAPI-based REST API for the Tech Salary Predictor.

## Features

- RESTful API endpoints
- Input validation with Pydantic
- CORS support for frontend
- Error handling and logging
- Model inference
- Rate limiting

## API Endpoints

### GET /
Health check endpoint

### POST /api/predict
Make a salary prediction

**Request:**
```json
{
  "location": "San Francisco",
  "years_experience": 5,
  "tech_stack": "Python/JavaScript",
  "industry": "Web Development",
  "company_size": "Large",
  "remote": true,
  "education_level": "Bachelor"
}
```

**Response:**
```json
{
  "predicted_salary": 145000,
  "confidence_interval": [140000, 150000],
  "model_version": "1.0",
  "features_used": ["location", "years_experience", "tech_stack", ...]
}
```

### GET /api/features
Get available feature values

**Response:**
```json
{
  "locations": ["San Francisco", "New York", ...],
  "tech_stacks": ["Python/JavaScript", ...],
  "industries": ["Web Development", ...],
  "company_sizes": ["Startup", "SME", "Large", "Enterprise"]
}
```

### POST /api/batch-predict
Batch prediction for multiple samples

## Running the API

```bash
cd backend
pip install -r requirements.txt
python main.py
```

The API will be available at http://localhost:8000

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

```bash
pytest tests/
```
