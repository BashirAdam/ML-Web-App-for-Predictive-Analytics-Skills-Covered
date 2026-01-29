"""Data loading and preprocessing utilities."""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Dict
import warnings

warnings.filterwarnings('ignore')


class DataLoader:
    """Load and preprocess salary data."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.raw_dir = self.data_dir / "raw"
        self.processed_dir = self.data_dir / "processed"
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
    
    def load_raw_data(self, filename: str = "tech_salaries.csv") -> pd.DataFrame:
        """Load raw CSV data."""
        filepath = self.raw_dir / filename
        if not filepath.exists():
            print(f"Creating sample dataset at {filepath}")
            df = self._create_sample_data()
            df.to_csv(filepath, index=False)
            return df
        return pd.read_csv(filepath)
    
    @staticmethod
    def _create_sample_data() -> pd.DataFrame:
        """Generate sample tech salary dataset."""
        np.random.seed(42)
        n_samples = 500
        
        locations = ['San Francisco', 'New York', 'Seattle', 'Austin', 'Boston', 
                     'Denver', 'Toronto', 'London', 'Berlin', 'Bangalore']
        tech_stacks = ['Python/JavaScript', 'Java/C++', 'Go/Rust', 'C#/.NET', 
                       'Ruby/Rails', 'Scala/Spark']
        industries = ['Web Development', 'Data Science', 'DevOps', 'Mobile', 
                      'Machine Learning', 'Cloud Infrastructure']
        company_sizes = ['Startup', 'SME', 'Large', 'Enterprise']
        
        data = {
            'id': range(1, n_samples + 1),
            'location': np.random.choice(locations, n_samples),
            'years_experience': np.random.randint(0, 20, n_samples),
            'tech_stack': np.random.choice(tech_stacks, n_samples),
            'industry': np.random.choice(industries, n_samples),
            'company_size': np.random.choice(company_sizes, n_samples),
            'remote': np.random.choice([True, False], n_samples),
            'education_level': np.random.choice(['Bachelor', 'Master', 'PhD', 'Bootcamp'], n_samples),
        }
        
        df = pd.DataFrame(data)
        
        # Generate salary based on features (with realistic relationships)
        base_salary = 60000
        experience_factor = df['years_experience'] * 3000
        location_factor = df['location'].map({
            'San Francisco': 30000, 'New York': 25000, 'Seattle': 20000,
            'Austin': 15000, 'Boston': 22000, 'Denver': 10000,
            'Toronto': 15000, 'London': 18000, 'Berlin': 8000, 'Bangalore': 5000
        })
        tech_stack_factor = df['tech_stack'].map({
            'Go/Rust': 15000, 'Scala/Spark': 12000, 'Python/JavaScript': 10000,
            'Java/C++': 8000, 'C#/.NET': 6000, 'Ruby/Rails': 5000
        })
        company_size_factor = df['company_size'].map({
            'Enterprise': 15000, 'Large': 12000, 'SME': 5000, 'Startup': 2000
        })
        industry_factor = df['industry'].map({
            'Machine Learning': 15000, 'Data Science': 12000, 'Cloud Infrastructure': 10000,
            'DevOps': 8000, 'Web Development': 5000, 'Mobile': 4000
        })
        
        # Add noise
        noise = np.random.normal(0, 5000, n_samples)
        
        df['salary'] = (base_salary + experience_factor + location_factor + 
                       tech_stack_factor + company_size_factor + industry_factor + noise).astype(int)
        
        # Ensure reasonable salary ranges
        df['salary'] = df['salary'].clip(lower=30000, upper=300000)
        
        return df
    
    def preprocess_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess data."""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.dropna(subset=['salary'])
        df = df.fillna(df.median(numeric_only=True))
        df = df.fillna(method='ffill').fillna(method='bfill')
        
        # Remove outliers (salary)
        Q1 = df['salary'].quantile(0.25)
        Q3 = df['salary'].quantile(0.75)
        IQR = Q3 - Q1
        df = df[(df['salary'] >= Q1 - 1.5 * IQR) & (df['salary'] <= Q3 + 1.5 * IQR)]
        
        return df
    
    def save_processed_data(self, df: pd.DataFrame, filename: str = "processed_salaries.csv"):
        """Save processed data."""
        filepath = self.processed_dir / filename
        df.to_csv(filepath, index=False)
        print(f"Processed data saved to {filepath}")
    
    def load_processed_data(self, filename: str = "processed_salaries.csv") -> pd.DataFrame:
        """Load processed data."""
        filepath = self.processed_dir / filename
        return pd.read_csv(filepath)
    
    @staticmethod
    def get_data_info(df: pd.DataFrame):
        """Print data information."""
        print(f"Shape: {df.shape}")
        print(f"\nData Types:\n{df.dtypes}")
        print(f"\nMissing Values:\n{df.isnull().sum()}")
        print(f"\nBasic Statistics:\n{df.describe()}")


if __name__ == "__main__":
    loader = DataLoader()
    
    # Load and process data
    df = loader.load_raw_data()
    print("Raw data loaded:")
    loader.get_data_info(df)
    
    df_processed = loader.preprocess_data(df)
    print("\nProcessed data:")
    loader.get_data_info(df_processed)
    
    loader.save_processed_data(df_processed)
