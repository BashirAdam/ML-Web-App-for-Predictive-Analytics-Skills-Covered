import React from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import './FeatureImportance.css';

const FeatureImportance = () => {
  const data = [
    { feature: 'Location', importance: 0.25 },
    { feature: 'Years Experience', importance: 0.22 },
    { feature: 'Tech Stack', importance: 0.20 },
    { feature: 'Industry', importance: 0.18 },
    { feature: 'Company Size', importance: 0.10 },
    { feature: 'Education', importance: 0.05 },
  ];

  return (
    <div className="feature-importance">
      <h2>Feature Importance</h2>
      <p className="description">
        How much each feature impacts the salary prediction
      </p>

      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="feature" angle={-45} textAnchor="end" height={80} />
          <YAxis label={{ value: 'Importance', angle: -90, position: 'insideLeft' }} />
          <Tooltip formatter={(value) => (value * 100).toFixed(1) + '%'} />
          <Bar dataKey="importance" fill="#3B82F6" />
        </BarChart>
      </ResponsiveContainer>

      <div className="insights">
        <h3>Key Insights</h3>
        <ul>
          <li>Location has the strongest impact on salary (25%)</li>
          <li>Experience level is also very important (22%)</li>
          <li>Tech stack choice significantly affects compensation (20%)</li>
          <li>Industry sector is another major factor (18%)</li>
        </ul>
      </div>
    </div>
  );
};

export default FeatureImportance;
