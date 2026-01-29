"""Model evaluation utilities."""

import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from typing import Dict, Tuple
import matplotlib.pyplot as plt


class ModelEvaluator:
    """Evaluate model performance."""
    
    @staticmethod
    def evaluate(y_true: np.ndarray, y_pred: np.ndarray) -> Dict:
        """Calculate evaluation metrics."""
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_true, y_pred)
        r2 = r2_score(y_true, y_pred)
        
        # Mean Absolute Percentage Error
        mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
        
        return {
            'mse': mse,
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'mape': mape
        }
    
    @staticmethod
    def print_evaluation(metrics: Dict, model_name: str = "Model"):
        """Print evaluation metrics."""
        print(f"\n{'='*50}")
        print(f"Model: {model_name}")
        print(f"{'='*50}")
        print(f"R² Score:           {metrics['r2']:.4f}")
        print(f"RMSE:               ${metrics['rmse']:,.2f}")
        print(f"MAE:                ${metrics['mae']:,.2f}")
        print(f"MAPE:               {metrics['mape']:.2f}%")
        print(f"MSE:                {metrics['mse']:,.2f}")
    
    @staticmethod
    def residuals_analysis(y_true: np.ndarray, y_pred: np.ndarray) -> Dict:
        """Analyze prediction residuals."""
        residuals = y_true - y_pred
        
        return {
            'mean': np.mean(residuals),
            'std': np.std(residuals),
            'min': np.min(residuals),
            'max': np.max(residuals),
            'median': np.median(residuals),
            'residuals': residuals
        }
    
    @staticmethod
    def plot_predictions(y_true: np.ndarray, y_pred: np.ndarray, 
                        title: str = "Predictions vs Actual"):
        """Plot predictions vs actual values."""
        plt.figure(figsize=(10, 6))
        plt.scatter(y_true, y_pred, alpha=0.5)
        plt.plot([y_true.min(), y_true.max()], 
                [y_true.min(), y_true.max()], 'r--', lw=2)
        plt.xlabel('Actual Salary')
        plt.ylabel('Predicted Salary')
        plt.title(title)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        return plt
    
    @staticmethod
    def plot_residuals(residuals: np.ndarray):
        """Plot residual distribution."""
        plt.figure(figsize=(12, 4))
        
        plt.subplot(1, 2, 1)
        plt.hist(residuals, bins=30, edgecolor='black')
        plt.xlabel('Residuals')
        plt.ylabel('Frequency')
        plt.title('Residuals Distribution')
        plt.grid(True, alpha=0.3)
        
        plt.subplot(1, 2, 2)
        plt.scatter(range(len(residuals)), residuals, alpha=0.5)
        plt.axhline(y=0, color='r', linestyle='--')
        plt.xlabel('Sample Index')
        plt.ylabel('Residuals')
        plt.title('Residuals Over Samples')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return plt


class PerformanceComparison:
    """Compare multiple models."""
    
    def __init__(self):
        self.results = {}
    
    def add_result(self, model_name: str, metrics: Dict):
        """Add model evaluation result."""
        self.results[model_name] = metrics
    
    def get_comparison_table(self):
        """Get comparison table of all models."""
        df_results = []
        for model_name, metrics in self.results.items():
            df_results.append({
                'Model': model_name,
                'R²': f"{metrics['r2']:.4f}",
                'RMSE': f"${metrics['rmse']:,.0f}",
                'MAE': f"${metrics['mae']:,.0f}",
                'MAPE': f"{metrics['mape']:.2f}%"
            })
        return df_results
    
    def rank_models(self):
        """Rank models by R² score."""
        sorted_models = sorted(self.results.items(), 
                             key=lambda x: x[1]['r2'], 
                             reverse=True)
        print("\nModel Rankings (by R² Score):")
        for i, (name, metrics) in enumerate(sorted_models, 1):
            print(f"{i}. {name}: {metrics['r2']:.4f}")


if __name__ == "__main__":
    # Example usage
    y_true = np.array([100000, 120000, 80000, 150000, 95000])
    y_pred = np.array([105000, 118000, 85000, 148000, 92000])
    
    evaluator = ModelEvaluator()
    metrics = evaluator.evaluate(y_true, y_pred)
    evaluator.print_evaluation(metrics, "Example Model")
    
    residuals_info = evaluator.residuals_analysis(y_true, y_pred)
    print(f"\nResiduals Mean: {residuals_info['mean']:.2f}")
    print(f"Residuals Std: {residuals_info['std']:.2f}")
