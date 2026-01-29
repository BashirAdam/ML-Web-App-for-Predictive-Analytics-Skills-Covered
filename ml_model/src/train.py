"""Main training pipeline."""

import sys
import os
import joblib
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from data_loader import DataLoader
from feature_engineering import FeatureEngineer, FeatureAnalyzer
from model_training import ModelTrainer
from model_evaluation import ModelEvaluator, PerformanceComparison


def main():
    """Run the complete training pipeline."""
    
    print("="*60)
    print("Tech Salary Predictor - ML Model Training Pipeline")
    print("="*60)
    
    # 1. Data Loading and Preprocessing
    print("\n[1/5] Loading and preprocessing data...")
    loader = DataLoader()
    df = loader.load_raw_data()
    print(f"  - Loaded {len(df)} salary records")
    
    df_processed = loader.preprocess_data(df)
    print(f"  - Cleaned data: {len(df_processed)} records")
    loader.save_processed_data(df_processed)
    
    # 2. Feature Engineering
    print("\n[2/5] Engineering features...")
    engineer = FeatureEngineer()
    X = engineer.fit_transform(df_processed)
    y = df_processed['salary'].values
    print(f"  - Features engineered: shape {X.shape}")
    print(f"  - Feature names: {engineer.get_feature_names()}")
    
    # Feature analysis
    analyzer = FeatureAnalyzer()
    corr_analysis = analyzer.correlation_analysis(df_processed)
    print("\n  Top 5 Correlated Features:")
    print(corr_analysis.head())
    
    # 3. Train-Test Split and Model Training
    print("\n[3/5] Training models...")
    trainer = ModelTrainer(random_state=42)
    X_train, X_test, y_train, y_test = trainer.train_test_split(X, y, test_size=0.2)
    
    print(f"  - Training set: {X_train.shape[0]} samples")
    print(f"  - Test set: {X_test.shape[0]} samples")
    
    # Train multiple models
    print("\n  Training XGBoost...")
    xgb_model = trainer.train_xgboost(X_train, y_train)
    
    print("  Training Random Forest...")
    rf_model = trainer.train_random_forest(X_train, y_train)
    
    print("  Training Linear Regression...")
    lr_model = trainer.train_linear_regression(X_train, y_train)
    
    # 4. Model Evaluation
    print("\n[4/5] Evaluating models...")
    evaluator = ModelEvaluator()
    comparison = PerformanceComparison()
    
    models_to_eval = [
        ('XGBoost', xgb_model),
        ('Random Forest', rf_model),
        ('Linear Regression', lr_model)
    ]
    
    for model_name, model in models_to_eval:
        y_pred = model.predict(X_test)
        metrics = evaluator.evaluate(y_test, y_pred)
        evaluator.print_evaluation(metrics, model_name)
        comparison.add_result(model_name, metrics)
    
    # Select best model
    print("\n[4/5] Selecting best model...")
    trainer.select_best_model(X_test, y_test)
    comparison.rank_models()
    
    # 5. Save the best model
    print("\n[5/5] Saving model artifacts...")
    best_model = trainer.get_best_model()
    
    # Create models directory
    models_dir = Path(__file__).parent.parent / "models"
    models_dir.mkdir(exist_ok=True)
    
    # Save model
    model_path = models_dir / "salary_model.pkl"
    joblib.dump(best_model, model_path)
    print(f"  - Model saved to: {model_path}")
    
    # Save feature engineer
    engineer_path = models_dir / "feature_engineer.pkl"
    joblib.dump(engineer, engineer_path)
    print(f"  - Feature engineer saved to: {engineer_path}")
    
    # Save feature names
    features_path = models_dir / "feature_names.pkl"
    joblib.dump(engineer.get_feature_names(), features_path)
    print(f"  - Feature names saved to: {features_path}")
    
    print("\n" + "="*60)
    print("✓ Training pipeline completed successfully!")
    print("="*60)
    print(f"\nBest Model: {trainer.best_model_name}")
    print(f"Model Location: {model_path}")
    print("\nYou can now use this model for predictions via the API.")


if __name__ == "__main__":
    main()
