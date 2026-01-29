// API client for communicating with the backend
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const salaryAPI = {
  /**
   * Get a salary prediction
   */
  predict: async (data) => {
    try {
      const response = await client.post('/api/predict', data);
      return response.data;
    } catch (error) {
      console.error('Prediction error:', error);
      throw error;
    }
  },

  /**
   * Get batch predictions
   */
  batchPredict: async (predictions) => {
    try {
      const response = await client.post('/api/batch-predict', {
        predictions: predictions,
      });
      return response.data;
    } catch (error) {
      console.error('Batch prediction error:', error);
      throw error;
    }
  },

  /**
   * Get available feature values
   */
  getFeatures: async () => {
    try {
      const response = await client.get('/api/features');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch features:', error);
      throw error;
    }
  },

  /**
   * Health check
   */
  healthCheck: async () => {
    try {
      const response = await client.get('/');
      return response.data;
    } catch (error) {
      console.error('Health check failed:', error);
      throw error;
    }
  },

  /**
   * Get API info
   */
  getInfo: async () => {
    try {
      const response = await client.get('/api/info');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch API info:', error);
      throw error;
    }
  },
};

export default salaryAPI;
