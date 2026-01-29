# Getting Started Guide

## 🎯 Project Overview

This is a **full-stack ML Web Application** that predicts tech job salaries. It demonstrates modern software engineering practices combining ML Engineering, Software Engineering, and Data Analysis.

### What You'll Learn

✅ **ML Engineering**
- Data collection and preparation
- Feature engineering and selection
- Model training and evaluation
- Model serialization and deployment

✅ **Software Engineering**
- REST API design with FastAPI
- Request/response validation
- Testing and error handling
- CI/CD pipelines with GitHub Actions

✅ **Data Analysis**
- Exploratory Data Analysis (EDA)
- Statistical analysis
- Feature importance analysis
- Data visualization

## 🚀 Quick Start (5 minutes)

### Option 1: Automated Setup

```bash
# Navigate to project directory
cd "ML Web App for Predictive Analytics Skills Covered"

# Run quick start script
python quickstart.py
```

### Option 2: Manual Setup

#### 1. Train ML Model

```bash
cd ml_model
pip install -r requirements.txt
python src/train.py
```

**Output:** `models/salary_model.pkl` (the trained model)

#### 2. Start Backend API

```bash
cd backend
pip install -r requirements.txt
python main.py
```

**Access:** http://localhost:8000
**Docs:** http://localhost:8000/docs

#### 3. Start Frontend (new terminal)

```bash
cd frontend
npm install
npm run dev
```

**Access:** http://localhost:5173

## 📚 Project Structure

```
salary-predictor/
├── ml_model/              # ML Engineering
│   ├── src/              # Source code
│   │   ├── data_loader.py
│   │   ├── feature_engineering.py
│   │   ├── model_training.py
│   │   └── train.py
│   ├── notebooks/        # Jupyter notebooks
│   ├── data/             # Datasets
│   ├── models/           # Trained models
│   └── requirements.txt
│
├── backend/               # Software Engineering (API)
│   ├── app/
│   │   ├── main.py       # FastAPI app
│   │   ├── routes.py     # API endpoints
│   │   ├── models.py     # Pydantic models
│   │   └── ml_handler.py # Model inference
│   ├── tests/            # Unit tests
│   ├── requirements.txt
│   └── main.py
│
├── frontend/              # React UI
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API client
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
├── .github/workflows/     # CI/CD
│   └── ci_cd.yml         # GitHub Actions
│
├── deployment/            # Deployment guides
│   ├── aws_deploy.md
│   └── gcp_deploy.md
│
├── docker-compose.yml     # Docker setup
├── Dockerfile             # Production image
└── README.md
```

## 🔧 Common Commands

### ML Model

```bash
# Train model
cd ml_model && python src/train.py

# Run EDA notebook
cd ml_model && jupyter notebook notebooks/01_eda.ipynb

# Test model
python src/train.py
```

### Backend API

```bash
# Start server
cd backend && python main.py

# Run tests
cd backend && pytest tests/ -v

# View API docs
# Open http://localhost:8000/docs in browser
```

### Frontend

```bash
# Development server
cd frontend && npm run dev

# Build for production
cd frontend && npm run build

# Preview build
cd frontend && npm run preview
```

### Docker

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down

# Rebuild images
docker-compose build --no-cache
```

## 📊 API Endpoints

### Get Salary Prediction

```bash
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "location": "San Francisco",
    "years_experience": 5,
    "tech_stack": "Python/JavaScript",
    "industry": "Web Development",
    "company_size": "Large",
    "remote": true,
    "education_level": "Bachelor"
  }'
```

**Response:**
```json
{
  "predicted_salary": 145000.0,
  "min_estimate": 130500.0,
  "max_estimate": 159500.0,
  "model_version": "1.0",
  "confidence_score": 0.85
}
```

### Get Available Features

```bash
curl http://localhost:8000/api/features
```

### Health Check

```bash
curl http://localhost:8000/
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pip install pytest pytest-asyncio httpx
pytest tests/ -v

# Run specific test
pytest tests/test_api.py::TestPredictEndpoint::test_valid_prediction -v

# With coverage
pytest tests/ --cov=app --cov-report=html
```

### Frontend Tests (Optional)

```bash
cd frontend
npm install vitest @testing-library/react
npm run test
```

## 🚢 Deployment

### Docker (Local)

```bash
docker-compose up -d
# Access: http://localhost

docker-compose down
```

### AWS Deployment

```bash
# See detailed guide in deployment/aws_deploy.md

# Quick summary:
# 1. Create EC2 instance (t2.micro - free tier)
# 2. Install Docker
# 3. Clone repo and run docker-compose
# 4. Configure security groups
# 5. Setup domain and SSL/TLS
```

### GCP Deployment

```bash
# See detailed guide in deployment/gcp_deploy.md

# Quick summary:
# 1. Build and push Docker image
# 2. Deploy to Cloud Run
# 3. Deploy frontend to Cloud Storage
# 4. Setup Cloud CDN
```

## 📈 Performance Metrics

### Model Metrics

After training, you should see:
- **R² Score:** > 0.75
- **RMSE:** < $15,000
- **MAE:** < $12,000

### API Metrics

- Response time: < 500ms
- Throughput: > 100 requests/second
- Error rate: < 0.1%

### Frontend

- Page load time: < 2s
- Time to interactive: < 3s
- Lighthouse score: > 80

## 🔐 Security

### Best Practices Implemented

1. **Input Validation** - Pydantic models validate all inputs
2. **CORS** - Configured for frontend origin
3. **Error Handling** - Graceful error responses
4. **Logging** - All activities logged
5. **Rate Limiting** - Can be added to API

### Deployment Security

1. Use HTTPS only
2. Environment variables for secrets
3. Database authentication
4. Network security groups/firewall rules
5. Regular backups

## 🐛 Troubleshooting

### Model Not Training

```bash
# Check dependencies
pip list | grep scikit-learn

# Verify data directory
ls -la ml_model/data/

# Re-train
cd ml_model && python src/train.py
```

### Backend Won't Start

```bash
# Check port is free
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill process using port
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows

# Restart
python main.py
```

### Frontend Won't Load

```bash
# Clear node modules
cd frontend && rm -rf node_modules package-lock.json
npm install
npm run dev

# Check Node version
node --version  # Should be 18+
```

### Docker Issues

```bash
# Clean up Docker
docker system prune -a
docker-compose build --no-cache
docker-compose up -d

# Check logs
docker-compose logs backend
docker-compose logs frontend
```

## 📚 Learning Resources

### ML Engineering
- [scikit-learn Tutorial](https://scikit-learn.org/stable/modules/preprocessing.html)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [Feature Engineering Guide](https://machinelearningmastery.com/discover-feature-engineering-how-to-engineer-features-and-how-to-get-good-at-it/)

### Software Engineering
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [REST API Design Best Practices](https://restfulapi.net/)
- [Testing in Python](https://docs.pytest.org/)

### Data Analysis
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [EDA Guide](https://en.wikipedia.org/wiki/Exploratory_data_analysis)
- [Data Visualization](https://matplotlib.org/tutorials/)

### DevOps
- [Docker Guide](https://docs.docker.com/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [AWS Free Tier](https://aws.amazon.com/free/)

## 🎓 Learning Path

1. **Week 1-2: ML Engineering**
   - Understand the data
   - Explore features
   - Train and evaluate models

2. **Week 3-4: Software Engineering**
   - Design API
   - Implement endpoints
   - Write tests

3. **Week 5-6: Frontend Development**
   - Create UI components
   - Integrate with API
   - Add visualizations

4. **Week 7-8: DevOps & Deployment**
   - Setup CI/CD
   - Containerize application
   - Deploy to cloud

5. **Ongoing: Monitoring & Optimization**
   - Monitor performance
   - Fix bugs
   - Optimize models

## 💡 Next Steps

### Enhance the Project

1. **Add Database** - Store predictions and user feedback
2. **User Authentication** - Protect endpoints with auth
3. **Advanced Analytics** - Add prediction history dashboard
4. **Mobile App** - Build React Native or Flutter app
5. **Real-time Updates** - WebSocket for live predictions
6. **A/B Testing** - Compare different models

### Advanced Features

1. **Model Versioning** - Track model versions and performance
2. **Feature Store** - Centralized feature management
3. **Experiment Tracking** - MLflow or Weights & Biases
4. **Data Pipeline** - Airflow for data processing
5. **Model Monitoring** - Detect model drift

## 📞 Support

### Getting Help

1. Check [README.md](README.md) for project overview
2. Review component-specific docs:
   - [ml_model/README.md](ml_model/README.md)
   - [backend/README.md](backend/README.md)
   - [frontend/README.md](frontend/README.md)
3. Check [deployment/README.md](deployment/README.md) for deployment issues

### Common Issues

See **Troubleshooting** section above for solutions.

---

**Happy coding! 🚀**

*Last updated: January 2026*
