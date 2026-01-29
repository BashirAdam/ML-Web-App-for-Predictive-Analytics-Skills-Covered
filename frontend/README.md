# Frontend - Tech Salary Predictor

React-based interactive frontend for the Tech Salary Predictor.

## Features

- Interactive prediction form
- Real-time salary predictions
- Results visualization
- Responsive design
- Modern UI with Tailwind CSS

## Tech Stack

- React 18
- Vite
- Axios
- Recharts (visualization)
- TailwindCSS

## Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Build for Production

```bash
npm run build
npm run preview
```

## Structure

```
src/
├── components/
│   ├── PredictionForm.jsx      # Main prediction form
│   ├── ResultsDisplay.jsx      # Display prediction results
│   └── FeatureImportance.jsx   # Feature importance charts
├── pages/
│   ├── Home.jsx                # Landing page
│   └── Analytics.jsx           # Analytics dashboard
├── services/
│   └── api.js                  # API client
├── App.jsx                     # Main App component
└── index.css                   # Global styles
```

## API Integration

The frontend communicates with the backend API at `http://localhost:8000`

Key endpoints:
- `POST /api/predict` - Single prediction
- `POST /api/batch-predict` - Multiple predictions
- `GET /api/features` - Get available features

## Building Production

```bash
npm run build
```

This creates an optimized build in the `dist/` directory.
