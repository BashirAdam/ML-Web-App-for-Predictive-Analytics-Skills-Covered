# ML Model Component

## Overview
This directory contains the machine learning model for predicting tech job salaries.

## Dataset
The model is trained on tech job salary data including:
- **Location**: City/Region
- **Experience**: Years in tech industry
- **Tech Stack**: Programming languages, frameworks, tools
- **Company Size**: Startup to Enterprise
- **Industry**: Web Dev, Data Science, DevOps, etc.

## Files

- `src/data_loader.py`: Load and explore data
- `src/feature_engineering.py`: Create and engineer features
- `src/model_training.py`: Train ML models
- `src/model_evaluation.py`: Evaluate and compare models
- `src/train.py`: Main training pipeline
- `models/salary_model.pkl`: Trained model artifact

## Training Pipeline

```bash
cd ml_model
pip install -r requirements.txt
python src/train.py
```

This will:
1. Load raw salary data
2. Perform EDA and preprocessing
3. Engineer features
4. Train XGBoost model
5. Evaluate performance
6. Save model to `models/salary_model.pkl`

## Notebooks

- `notebooks/01_eda.ipynb`: Exploratory Data Analysis
- `notebooks/02_model_training.ipynb`: Model development and experimentation

## Configuration

See `config.yaml` for model hyperparameters and settings.
