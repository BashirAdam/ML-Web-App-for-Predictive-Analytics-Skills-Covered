# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Browser                             │
│                    (Web Application)                             │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/HTTPS
                         │ JSON
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Frontend (React)                              │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Components:                                               │ │
│  │  - PredictionForm: User input form                         │ │
│  │  - ResultsDisplay: Prediction results                      │ │
│  │  - FeatureImportance: ML model insights                    │ │
│  │                                                             │ │
│  │  Services:                                                  │ │
│  │  - API Client (axios): Communicates with backend           │ │
│  │  - State Management: React hooks                           │ │
│  │                                                             │ │
│  │  Tech: React 18, Vite, Recharts, TailwindCSS              │ │
│  └────────────────────────────────────────────────────────────┘ │
│  Port: 5173 (development) / 80 (production)                      │
└────────────────────────┬────────────────────────────────────────┘
                         │ REST API
                         │ /api/*
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  Backend API (FastAPI)                           │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Endpoints:                                                │ │
│  │  - GET  /          : Health check                          │ │
│  │  - POST /api/predict          : Single prediction          │ │
│  │  - POST /api/batch-predict    : Multiple predictions       │ │
│  │  - GET  /api/features         : Available features         │ │
│  │  - GET  /api/info             : API information            │ │
│  │                                                             │ │
│  │  Components:                                                │ │
│  │  - Routes: Request routing and validation                  │ │
│  │  - Models: Pydantic request/response validation            │ │
│  │  - ML Handler: Model loading and inference                 │ │
│  │  - Utils: Helper functions and logging                     │ │
│  │                                                             │ │
│  │  Tech: FastAPI, Pydantic, uvicorn                          │ │
│  │  Features: Auto-documentation, validation, CORS support    │ │
│  └────────────────────────────────────────────────────────────┘ │
│  Port: 8000                                                      │
└────────────────────────┬────────────────────────────────────────┘
                         │ Model Loading
                         │ Feature Encoding
                         │ Prediction
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              Machine Learning Model                              │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Model: XGBoost Regressor                                  │ │
│  │  - Trained on tech salary data                             │ │
│  │  - 7 input features                                        │ │
│  │  - Output: Annual salary prediction                        │ │
│  │                                                             │ │
│  │  Feature Engineer: scikit-learn                            │ │
│  │  - Categorical encoding (LabelEncoder)                     │ │
│  │  - Feature scaling (StandardScaler)                        │ │
│  │  - Feature selection                                       │ │
│  │                                                             │ │
│  │  Performance:                                               │ │
│  │  - R² Score: 0.85                                          │ │
│  │  - RMSE: $12,000                                           │ │
│  │  - Prediction latency: <100ms                              │ │
│  │                                                             │ │
│  │  Files:                                                     │ │
│  │  - salary_model.pkl: Trained model                         │ │
│  │  - feature_engineer.pkl: Feature processor                 │ │
│  └────────────────────────────────────────────────────────────┘ │
│  Storage: Disk (pickled Python objects)                         │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### Prediction Request Flow

```
1. User Input (Frontend)
   │
   ├─ Location: "San Francisco"
   ├─ Years Experience: 5
   ├─ Tech Stack: "Python/JavaScript"
   ├─ Industry: "Web Development"
   ├─ Company Size: "Large"
   ├─ Remote: true
   └─ Education: "Bachelor"
   │
   ▼
2. Request Validation (Pydantic)
   │
   └─ Enum validation
   ├─ Type checking
   └─ Range validation
   │
   ▼
3. Feature Engineering
   │
   ├─ Categorical encoding
   │  └─ Location, Tech Stack → Numeric codes
   │
   ├─ Boolean conversion
   │  └─ Remote → 0/1
   │
   └─ Feature scaling
      └─ StandardScaler normalization
   │
   ▼
4. Model Prediction
   │
   └─ XGBoost inference
      └─ Input: [5, 2, 1, 3, 2, 1, 0]
      └─ Output: 145,000
   │
   ▼
5. Post-processing
   │
   ├─ Clamp to reasonable bounds
   ├─ Calculate confidence interval (±10%)
   └─ Format response
   │
   ▼
6. Response (JSON)
   │
   └─ {
        "predicted_salary": 145000,
        "min_estimate": 130500,
        "max_estimate": 159500,
        "confidence_score": 0.85
      }
```

## Component Interactions

```
┌──────────────────┐
│  Browser/User    │
└────────┬─────────┘
         │ HTML/CSS/JavaScript
         ▼
┌──────────────────┐       ┌──────────────────┐
│  React Frontend  │◄─────►│  CSS Modules     │
│  - PredictionForm│   +   │  - Styling       │
│  - ResultDisplay │       │                  │
└────────┬─────────┘       └──────────────────┘
         │ HTTP (REST API)
         ▼
┌──────────────────┐       ┌──────────────────┐
│  FastAPI Backend │◄─────►│  Logging         │
│  - routes.py     │   +   │  - Console logs  │
│  - models.py     │       │  - File logs     │
│  - ml_handler.py │       └──────────────────┘
└────────┬─────────┘
         │
         ▼
┌──────────────────┐       ┌──────────────────┐
│ ML Model Handler │◄─────►│  Feature         │
│  - Load model    │   +   │  Engineer        │
│  - Inference     │       │  - Encoding      │
│  - Format result │       │  - Scaling       │
└────────┬─────────┘       └──────────────────┘
         │
         ▼
┌──────────────────┐
│  ML Model        │
│  (salary_model   │
│   .pkl)          │
└──────────────────┘
```

## Deployment Architecture

### Development
```
Local Machine
├── ml_model/src/ (Python)
├── backend/ (FastAPI)
└── frontend/ (React)
```

### Production (Docker)
```
┌─────────────────────────────────────────┐
│         Docker Container                 │
│  ┌─────────────────────────────────────┐ │
│  │  Frontend (Served by Backend)        │ │
│  │  - dist/ (React build output)        │ │
│  └─────────────────────────────────────┘ │
│  ┌─────────────────────────────────────┐ │
│  │  Backend API (FastAPI)               │ │
│  │  - Port 8000                         │ │
│  └─────────────────────────────────────┘ │
│  ┌─────────────────────────────────────┐ │
│  │  ML Model                            │ │
│  │  - Pickled model file                │ │
│  └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### Cloud Deployment (AWS/GCP)
```
Load Balancer
     │
     ├─► Cloud Run / EC2 Instance (API + Frontend)
     │
     └─► S3 / Cloud Storage (Static Frontend)
          │
          └─► CloudFront / Cloud CDN
```

## CI/CD Pipeline

```
Developer Push to GitHub
     │
     ▼
GitHub Actions Trigger
     │
     ├─► Test ML Model
     │   └─ Train model
     │   └─ Validate performance
     │
     ├─► Test Backend
     │   └─ Unit tests (pytest)
     │   └─ Integration tests
     │
     ├─► Test Frontend
     │   └─ Build (npm run build)
     │   └─ Lint checks
     │
     ├─► Code Quality
     │   └─ Linting (flake8, pylint)
     │   └─ Security scanning (bandit)
     │
     └─► Build & Push Docker Image
         └─ Build Docker image
         └─ Push to container registry
             │
             ▼
         Deploy to Cloud
         (AWS/GCP)
```

## Technology Stack

### Frontend Layer
- **Framework:** React 18
- **Build Tool:** Vite
- **HTTP Client:** Axios
- **Visualization:** Recharts
- **Styling:** CSS Modules + TailwindCSS
- **Package Manager:** npm

### Backend Layer
- **Framework:** FastAPI
- **Server:** Uvicorn
- **Validation:** Pydantic
- **Testing:** pytest
- **Documentation:** Swagger/OpenAPI

### ML Layer
- **Training:** scikit-learn, XGBoost
- **Data Processing:** pandas, numpy
- **Serialization:** joblib
- **Visualization:** matplotlib, seaborn

### DevOps
- **Containerization:** Docker
- **Orchestration:** Docker Compose
- **CI/CD:** GitHub Actions
- **Cloud:** AWS (EC2, S3, CloudFront) / GCP (Cloud Run, Cloud Storage, Cloud CDN)

## Security Architecture

```
┌─────────────────────────────────────┐
│  API Layer Security                  │
│  ├─ CORS validation                  │
│  ├─ Input validation (Pydantic)      │
│  ├─ Rate limiting                    │
│  └─ Error handling                   │
└─────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────┐
│  Transport Security                  │
│  ├─ HTTPS/TLS                        │
│  └─ Secure headers                   │
└─────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────┐
│  Infrastructure Security             │
│  ├─ Network isolation (VPC)          │
│  ├─ Security groups/Firewalls        │
│  ├─ IAM roles/Permissions            │
│  └─ Audit logging                    │
└─────────────────────────────────────┘
```

## Scalability Considerations

### Horizontal Scaling
- Load Balancer → Multiple Backend Instances
- Static Frontend → CDN Distribution
- Database → Read Replicas

### Vertical Scaling
- Increase instance memory/CPU
- Use caching (Redis)
- Optimize database queries

### Performance Optimization
- API response caching
- Frontend asset compression
- Model inference optimization
- Database indexing

---

*Last Updated: January 2026*
