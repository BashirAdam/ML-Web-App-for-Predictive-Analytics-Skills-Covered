import React, { useState } from 'react';
import PredictionForm from './components/PredictionForm';
import ResultsDisplay from './components/ResultsDisplay';
import FeatureImportance from './components/FeatureImportance';
import './App.css';

function App() {
  const [prediction, setPrediction] = useState(null);

  const handlePredictionSuccess = (result) => {
    setPrediction(result);
  };

  return (
    <div className="app">
      <header className="header">
        <div className="container">
          <h1>Tech Salary Predictor</h1>
          <p>Predict tech job salaries based on location, experience, and tech stack</p>
        </div>
      </header>

      <main className="main">
        <div className="container">
          <div className="content">
            <div className="form-section">
              <PredictionForm onPredictionSuccess={handlePredictionSuccess} />
            </div>

            <div className="results-section">
              {prediction && <ResultsDisplay prediction={prediction} />}
              <FeatureImportance />
            </div>
          </div>
        </div>
      </main>

      <footer className="footer">
        <div className="container">
          <p>&copy; 2026 Tech Salary Predictor. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
