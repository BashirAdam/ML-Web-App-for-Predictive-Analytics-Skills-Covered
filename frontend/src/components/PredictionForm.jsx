import React, { useState, useEffect } from 'react';
import salaryAPI from '../services/api';
import './PredictionForm.css';

const PredictionForm = ({ onPredictionSuccess }) => {
  const [formData, setFormData] = useState({
    location: 'San Francisco',
    years_experience: 5,
    tech_stack: 'Python/JavaScript',
    industry: 'Web Development',
    company_size: 'Large',
    remote: false,
    education_level: 'Bachelor',
  });

  const [features, setFeatures] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Load available features on component mount
  useEffect(() => {
    const loadFeatures = async () => {
      try {
        const data = await salaryAPI.getFeatures();
        setFeatures(data);
      } catch (err) {
        console.error('Failed to load features:', err);
        setError('Failed to load feature options');
      }
    };
    loadFeatures();
  }, []);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData({
      ...formData,
      [name]: type === 'checkbox' ? checked : value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const prediction = await salaryAPI.predict(formData);
      onPredictionSuccess(prediction);
    } catch (err) {
      setError('Failed to get prediction. Please try again.');
      console.error('Prediction error:', err);
    } finally {
      setLoading(false);
    }
  };

  if (!features) {
    return <div className="loading">Loading form...</div>;
  }

  return (
    <form className="prediction-form" onSubmit={handleSubmit}>
      <h2>Tech Salary Predictor</h2>

      {error && <div className="error-message">{error}</div>}

      <div className="form-group">
        <label htmlFor="location">Location</label>
        <select
          id="location"
          name="location"
          value={formData.location}
          onChange={handleChange}
          required
        >
          {features.locations.map((loc) => (
            <option key={loc} value={loc}>
              {loc}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="years_experience">
          Years of Experience: {formData.years_experience}
        </label>
        <input
          id="years_experience"
          type="range"
          name="years_experience"
          min="0"
          max="50"
          value={formData.years_experience}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="tech_stack">Tech Stack</label>
        <select
          id="tech_stack"
          name="tech_stack"
          value={formData.tech_stack}
          onChange={handleChange}
          required
        >
          {features.tech_stacks.map((stack) => (
            <option key={stack} value={stack}>
              {stack}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="industry">Industry</label>
        <select
          id="industry"
          name="industry"
          value={formData.industry}
          onChange={handleChange}
          required
        >
          {features.industries.map((ind) => (
            <option key={ind} value={ind}>
              {ind}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="company_size">Company Size</label>
        <select
          id="company_size"
          name="company_size"
          value={formData.company_size}
          onChange={handleChange}
          required
        >
          {features.company_sizes.map((size) => (
            <option key={size} value={size}>
              {size}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="education_level">Education Level</label>
        <select
          id="education_level"
          name="education_level"
          value={formData.education_level}
          onChange={handleChange}
          required
        >
          {features.education_levels.map((edu) => (
            <option key={edu} value={edu}>
              {edu}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group checkbox">
        <label>
          <input
            type="checkbox"
            name="remote"
            checked={formData.remote}
            onChange={handleChange}
          />
          Remote Position
        </label>
      </div>

      <button type="submit" disabled={loading} className="submit-btn">
        {loading ? 'Predicting...' : 'Predict Salary'}
      </button>
    </form>
  );
};

export default PredictionForm;
