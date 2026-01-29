# Tech Salary Predictor

A full-stack ML web application that predicts tech job salaries based on location, experience, and tech stack.

## 🎯 Project Overview

This project demonstrates:
- **ML Engineering**: Data collection, preprocessing, model training, and evaluation
- **Software Engineering**: REST API design, testing, CI/CD pipelines
- **Data Analysis**: EDA, feature engineering, model interpretability

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Frontend (React)                  │
│              Interactive Prediction UI              │
└──────────────────────┬──────────────────────────────┘
                       │ (REST API)
┌──────────────────────▼──────────────────────────────┐
│                Backend (FastAPI)                    │
│         API Routes, Input Validation, Auth         │
└──────────────────────┬──────────────────────────────┘
                       │ (Model Loading)
┌──────────────────────▼──────────────────────────────┐
│           ML Model (scikit-learn/XGBoost)           │
│    Salary Prediction, Feature Importance Analysis  │
└─────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
.
├── ml_model/                 # ML Engineering
│   ├── data/
│   │   ├── raw/             # Raw scraped salary data
│   │   └── processed/       # Cleaned, processed data
│   ├── notebooks/           # Jupyter notebooks for EDA
│   │   └── 01_eda.ipynb
│   │   └── 02_model_training.ipynb
│   ├── src/
│   │   ├── data_loader.py   # Data loading & preprocessing
│   │   ├── feature_engineering.py
│   │   ├── model_training.py
│   │   ├── model_evaluation.py
│   │   └── train.py         # Main training script
│   ├── models/              # Trained model artifacts
│   │   └── salary_model.pkl
│   ├── requirements.txt
│   └── config.yaml
│
├── backend/                  # Software Engineering (API)
│   ├── app/
│   │   ├── main.py          # FastAPI app initialization
│   │   ├── models.py        # Pydantic models for request/response
│   │   ├── routes.py        # API endpoints
│   │   ├── ml_handler.py    # Model inference
│   │   └── utils.py         # Utility functions
│   ├── tests/               # Unit & integration tests
│   │   ├── test_api.py
│   │   └── test_ml_handler.py
│   ├── requirements.txt
│   ├── main.py              # Entry point
│   └── config.py
│
├── frontend/                 # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── PredictionForm.jsx
│   │   │   ├── ResultsDisplay.jsx
│   │   │   └── FeatureImportance.jsx
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   └── Analytics.jsx
│   │   ├── services/        # API client
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── .github/
│   └── workflows/
│       └── ci_cd.yml        # GitHub Actions pipeline
│
├── deployment/
│   ├── Dockerfile           # Docker containerization
│   ├── docker-compose.yml
│   ├── aws_deploy.md        # AWS deployment guide
│   └── gcp_deploy.md        # GCP deployment guide
│
├── .gitignore
├── docker-compose.yml
└── README.md
```

## 🚀 Quick Start

### 1. Setup ML Model
```bash
cd ml_model
pip install -r requirements.txt
python src/train.py
```

### 2. Start Backend API
```bash
cd backend
pip install -r requirements.txt
python main.py
```

API will be available at `http://localhost:8000`

### 3. Start Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend will be available at `http://localhost:5173`

## 🔄 CI/CD Pipeline

- **Triggers**: On push to main/develop branches
- **Steps**:
  - Linting & format checking
  - Unit tests
  - Model validation
  - Docker build
  - Push to registry

## 📊 Features

### ML Model
- **Algorithm**: XGBoost Regressor
- **Features**: 
  - Location (city-level salary variations)
  - Experience (years in tech)
  - Tech Stack (programming languages, frameworks)
  - Company Size
  - Industry
- **Performance**: RMSE, MAE, R² scores
- **Explainability**: SHAP values, feature importance

### API
- REST endpoints with FastAPI
- Input validation (Pydantic)
- CORS support for frontend
- Rate limiting
- Error handling
- Logging

### Frontend
- Real-time prediction form
- Results visualization
- Feature importance charts
- Historical predictions
- Responsive design

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | FastAPI, Python 3.9+ |
| **ML** | scikit-learn, XGBoost, pandas, numpy |
| **Frontend** | React, Vite, Axios, Recharts |
| **DevOps** | Docker, GitHub Actions, AWS/GCP |
| **Database** | SQLite (local), PostgreSQL (production) |

## 📈 Learning Outcomes

### ML Engineering
- ✅ Dataset collection and web scraping
- ✅ Exploratory Data Analysis (EDA)
- ✅ Feature engineering and selection
- ✅ Model training and hyperparameter tuning
- ✅ Cross-validation and evaluation metrics
- ✅ Model serialization and versioning

### Software Engineering
- ✅ REST API design principles
- ✅ Input validation and error handling
- ✅ Unit and integration testing
- ✅ Code organization and best practices
- ✅ CI/CD pipeline automation
- ✅ Docker containerization

### Data Analysis
- ✅ Statistical analysis
- ✅ Data visualization
- ✅ Correlation analysis
- ✅ Outlier detection
- ✅ Distribution analysis

## 🔐 Deployment Options

### AWS (Free Tier)
- **Compute**: EC2 (t2.micro)
- **Database**: RDS (PostgreSQL)
- **Storage**: S3
- **CI/CD**: GitHub Actions

### GCP (Free Trial)
- **Compute**: Cloud Run
- **Database**: Cloud SQL
- **Storage**: Cloud Storage
- **CI/CD**: Cloud Build

## 📝 Documentation

- [ML Model README](./ml_model/README.md)
- [Backend API Documentation](./backend/README.md)
- [Frontend Setup](./frontend/README.md)
- [Deployment Guides](./deployment/)

## 🤝 Contributing

1. Create a feature branch
2. Make changes
3. Run tests: `pytest`
4. Submit PR

## 📄 License

MIT License

---

**Last Updated**: January 2026
