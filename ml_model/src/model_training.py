"""Model training utilities."""

import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.linear_model import LinearRegression
from typing import Tuple, Dict


class ModelTrainer:
    """Train and manage ML models."""
    
    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self.models = {}
        self.best_model = None
        self.best_model_name = None
    
    def train_test_split(self, X: np.ndarray, y: np.ndarray, 
                        test_size: float = 0.2) -> Tuple:
        """Split data into train and test sets."""
        return train_test_split(X, y, test_size=test_size, 
                               random_state=self.random_state)
    
    def train_xgboost(self, X_train: np.ndarray, y_train: np.ndarray,
                     params: Dict = None) -> XGBRegressor:
        """Train XGBoost model."""
        if params is None:
            params = {
                'max_depth': 6,
                'learning_rate': 0.1,
                'n_estimators': 200,
                'subsample': 0.8,
                'colsample_bytree': 0.8,
                'objective': 'reg:squarederror',
                'random_state': self.random_state,
                'verbosity': 0
            }
        
        model = XGBRegressor(**params)
        model.fit(X_train, y_train)
        self.models['xgboost'] = model
        return model
    
    def train_random_forest(self, X_train: np.ndarray, y_train: np.ndarray,
                           params: Dict = None) -> RandomForestRegressor:
        """Train Random Forest model."""
        if params is None:
            params = {
                'n_estimators': 100,
                'max_depth': 10,
                'min_samples_split': 5,
                'min_samples_leaf': 2,
                'random_state': self.random_state,
                'n_jobs': -1
            }
        
        model = RandomForestRegressor(**params)
        model.fit(X_train, y_train)
        self.models['random_forest'] = model
        return model
    
    def train_linear_regression(self, X_train: np.ndarray, 
                               y_train: np.ndarray) -> LinearRegression:
        """Train Linear Regression model."""
        model = LinearRegression()
        model.fit(X_train, y_train)
        self.models['linear_regression'] = model
        return model
    
    def cross_validate(self, model, X: np.ndarray, y: np.ndarray,
                      n_splits: int = 5) -> Dict:
        """Perform cross-validation."""
        kf = KFold(n_splits=n_splits, shuffle=True, 
                   random_state=self.random_state)
        
        # Negative MSE scores (sklearn convention)
        mse_scores = cross_val_score(model, X, y, cv=kf, 
                                     scoring='neg_mean_squared_error')
        rmse_scores = np.sqrt(-mse_scores)
        
        r2_scores = cross_val_score(model, X, y, cv=kf, scoring='r2')
        
        return {
            'rmse_mean': rmse_scores.mean(),
            'rmse_std': rmse_scores.std(),
            'r2_mean': r2_scores.mean(),
            'r2_std': r2_scores.std(),
            'rmse_scores': rmse_scores,
            'r2_scores': r2_scores
        }
    
    def select_best_model(self, X_val: np.ndarray, y_val: np.ndarray) -> str:
        """Select best model based on validation performance."""
        best_score = -np.inf
        best_model_name = None
        
        for name, model in self.models.items():
            score = model.score(X_val, y_val)  # R² score
            print(f"{name}: R² = {score:.4f}")
            if score > best_score:
                best_score = score
                best_model_name = name
        
        self.best_model = self.models[best_model_name]
        self.best_model_name = best_model_name
        print(f"\nBest model: {best_model_name}")
        return best_model_name
    
    def get_best_model(self):
        """Get best trained model."""
        return self.best_model


if __name__ == "__main__":
    from data_loader import DataLoader
    from feature_engineering import FeatureEngineer
    
    # Load and process data
    loader = DataLoader()
    df = loader.load_raw_data()
    df = loader.preprocess_data(df)
    
    # Engineer features
    engineer = FeatureEngineer()
    X = engineer.fit_transform(df)
    y = df['salary'].values
    
    # Train models
    trainer = ModelTrainer()
    X_train, X_test, y_train, y_test = trainer.train_test_split(X, y)
    
    print("Training XGBoost...")
    xgb_model = trainer.train_xgboost(X_train, y_train)
    print(f"XGBoost R² on test set: {xgb_model.score(X_test, y_test):.4f}")
    
    print("\nTraining Random Forest...")
    rf_model = trainer.train_random_forest(X_train, y_train)
    print(f"Random Forest R² on test set: {rf_model.score(X_test, y_test):.4f}")
    
    print("\nTraining Linear Regression...")
    lr_model = trainer.train_linear_regression(X_train, y_train)
    print(f"Linear Regression R² on test set: {lr_model.score(X_test, y_test):.4f}")
    
    print("\nSelecting best model...")
    trainer.select_best_model(X_test, y_test)
