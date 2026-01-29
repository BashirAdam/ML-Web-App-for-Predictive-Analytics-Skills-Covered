import React from 'react';
import './ResultsDisplay.css';

const ResultsDisplay = ({ prediction }) => {
  if (!prediction) {
    return null;
  }

  const formattedSalary = new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    maximumFractionDigits: 0,
  }).format(prediction.predicted_salary);

  const formattedMin = new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    maximumFractionDigits: 0,
  }).format(prediction.min_estimate);

  const formattedMax = new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    maximumFractionDigits: 0,
  }).format(prediction.max_estimate);

  return (
    <div className="results-display">
      <h2>Prediction Results</h2>

      <div className="salary-card">
        <div className="main-prediction">
          <p className="label">Predicted Annual Salary</p>
          <p className="salary">{formattedSalary}</p>
        </div>

        <div className="confidence">
          <p className="label">Confidence Score</p>
          <p className="score">
            {(prediction.confidence_score * 100).toFixed(1)}%
          </p>
        </div>
      </div>

      <div className="estimates-card">
        <div className="estimate">
          <p className="label">Lower Bound Estimate</p>
          <p className="value">{formattedMin}</p>
        </div>
        <div className="estimate">
          <p className="label">Upper Bound Estimate</p>
          <p className="value">{formattedMax}</p>
        </div>
      </div>

      <div className="model-info">
        <p>Model Version: {prediction.model_version}</p>
      </div>
    </div>
  );
};

export default ResultsDisplay;
