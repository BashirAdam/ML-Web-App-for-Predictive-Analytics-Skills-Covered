"""Feature engineering utilities."""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from typing import Tuple, Dict, List


class FeatureEngineer:
    """Create and engineer features for the model."""
    
    def __init__(self):
        self.label_encoders: Dict[str, LabelEncoder] = {}
        self.scaler = StandardScaler()
        self.feature_names = []
    
    def fit_transform(self, df: pd.DataFrame) -> np.ndarray:
        """Fit and transform features."""
        df_processed = df.copy()
        
        # Encode categorical variables
        categorical_cols = ['location', 'tech_stack', 'industry', 'company_size', 'education_level']
        for col in categorical_cols:
            if col in df_processed.columns:
                le = LabelEncoder()
                df_processed[col] = le.fit_transform(df_processed[col].astype(str))
                self.label_encoders[col] = le
        
        # Convert boolean to int
        df_processed['remote'] = df_processed['remote'].astype(int)
        
        # Select features (exclude id and target)
        feature_cols = [col for col in df_processed.columns 
                       if col not in ['id', 'salary']]
        self.feature_names = feature_cols
        
        # Scale features
        X = df_processed[feature_cols].values
        X_scaled = self.scaler.fit_transform(X)
        
        return X_scaled
    
    def transform(self, df: pd.DataFrame) -> np.ndarray:
        """Transform features using fitted encoders."""
        df_processed = df.copy()
        
        # Encode categorical variables using fitted encoders
        for col, le in self.label_encoders.items():
            if col in df_processed.columns:
                df_processed[col] = le.transform(df_processed[col].astype(str))
        
        # Convert boolean to int
        if 'remote' in df_processed.columns:
            df_processed['remote'] = df_processed['remote'].astype(int)
        
        # Scale features
        X = df_processed[self.feature_names].values
        X_scaled = self.scaler.transform(X)
        
        return X_scaled
    
    def get_feature_names(self) -> List[str]:
        """Get feature names."""
        return self.feature_names
    
    def encode_single_sample(self, sample: Dict) -> np.ndarray:
        """Encode a single sample for prediction."""
        # Create a dataframe from the sample
        df = pd.DataFrame([sample])
        
        # Encode categorical variables
        for col, le in self.label_encoders.items():
            if col in df.columns:
                df[col] = le.transform(df[col].astype(str))
        
        # Convert boolean to int
        if 'remote' in df.columns:
            df['remote'] = df['remote'].astype(int)
        
        # Scale features
        X = df[self.feature_names].values
        X_scaled = self.scaler.transform(X)
        
        return X_scaled[0]


class FeatureAnalyzer:
    """Analyze feature importance and relationships."""
    
    @staticmethod
    def feature_importance(model, feature_names: List[str]) -> pd.DataFrame:
        """Get feature importance from model."""
        if hasattr(model, 'feature_importances_'):
            importances = model.feature_importances_
            indices = np.argsort(importances)[::-1]
            
            importance_df = pd.DataFrame({
                'feature': [feature_names[i] for i in indices],
                'importance': importances[indices]
            })
            return importance_df
        return None
    
    @staticmethod
    def correlation_analysis(df: pd.DataFrame, target: str = 'salary') -> pd.DataFrame:
        """Analyze feature correlations with target."""
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        correlations = df[numeric_cols].corr()[target].sort_values(ascending=False)
        return pd.DataFrame({
            'feature': correlations.index,
            'correlation': correlations.values
        })


if __name__ == "__main__":
    from data_loader import DataLoader
    
    loader = DataLoader()
    df = loader.load_raw_data()
    df = loader.preprocess_data(df)
    
    # Test feature engineering
    engineer = FeatureEngineer()
    X = engineer.fit_transform(df)
    print(f"Features shape: {X.shape}")
    print(f"Feature names: {engineer.get_feature_names()}")
    
    # Test correlation analysis
    analyzer = FeatureAnalyzer()
    corr_analysis = analyzer.correlation_analysis(df)
    print("\nCorrelation with salary:")
    print(corr_analysis)
