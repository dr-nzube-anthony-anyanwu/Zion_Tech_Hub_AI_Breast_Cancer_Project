"""
FastAPI Backend for Zion Tech Hub AI Breast Cancer Detection System
Provides REST API endpoints for tumor prediction
"""

import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress TensorFlow warnings

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np
from typing import List, Dict

# Global variables for models
model = None
scaler = None

# Initialize FastAPI app
app = FastAPI(
    title="Zion Tech Hub AI - Breast Cancer Detection API",
    description="Advanced ML API for breast cancer tumor classification",
    version="1.0.0"
)

# Add CORS middleware to allow requests from Streamlit
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define request/response models
class PredictionRequest(BaseModel):
    """Request model for prediction"""
    features: List[float]
    
    class Config:
        schema_extra = {
            "example": {
                "features": [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062,
                            0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035,
                            13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075]
            }
        }

class PredictionResponse(BaseModel):
    """Response model for prediction"""
    prediction_class: int
    prediction_label: str
    confidence_score: float
    confidence_percentage: str
    message: str

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str

# Load model and scaler at startup
@app.on_event("startup")
async def load_models():
    """Load ML models on startup"""
    global model, scaler
    try:
        print("📦 Loading models...")
        scaler = joblib.load('scaler.joblib')
        print("✅ Scaler loaded successfully")
        
        # Import TensorFlow here to avoid early import issues
        try:
            from tensorflow import keras
            model = keras.models.load_model('best_mlp.keras')
            print("✅ Keras model loaded successfully")
        except Exception as tf_error:
            print(f"❌ TensorFlow Error: {tf_error}")
            raise
            
    except Exception as e:
        print(f"❌ Error loading models: {e}")
        raise

# API Endpoints

@app.get("/", tags=["Info"])
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Zion Tech Hub AI - Breast Cancer Detection API",
        "version": "1.0.0",
        "description": "Advanced ML API for breast cancer tumor classification",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "predict_named": "/predict_named",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    if model is None or scaler is None:
        return HealthResponse(
            status="unhealthy",
            message="Models not loaded"
        )
    return HealthResponse(
        status="healthy",
        message="API and models are ready for predictions"
    )

@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
async def predict(request: PredictionRequest):
    """
    Make a prediction for breast cancer tumor classification
    
    - **features**: List of 30 float values representing tumor measurements
    - Returns: prediction_class (0=Malignant, 1=Benign), confidence_score, label
    """
    if model is None or scaler is None:
        raise HTTPException(status_code=503, detail="Models not loaded")
    
    try:
        # Validate input
        if len(request.features) != 30:
            raise ValueError(f"Expected 30 features, got {len(request.features)}")
        
        # Convert features to numpy array
        features_array = np.array(request.features).reshape(1, -1)
        
        # Scale the features
        scaled_features = scaler.transform(features_array)
        
        # Make prediction
        prediction_output = model.predict(scaled_features, verbose=0)
        
        # Handle different prediction output formats
        if isinstance(prediction_output, np.ndarray):
            if prediction_output.ndim == 2:
                # Shape (1, 1) - regression or binary classification
                prediction_proba = float(prediction_output[0, 0])
            elif prediction_output.ndim == 1:
                prediction_proba = float(prediction_output[0])
            else:
                raise ValueError(f"Unexpected prediction shape: {prediction_output.shape}")
        else:
            prediction_proba = float(prediction_output)
        
        # Ensure prediction is between 0 and 1
        prediction_proba = float(np.clip(prediction_proba, 0, 1))
        prediction_class = int(prediction_proba >= 0.5)
        
        # Convert to readable labels
        if prediction_class == 1:
            label = "Benign"
            confidence = prediction_proba
        else:
            label = "Malignant"
            confidence = 1 - prediction_proba
        
        confidence_pct = f"{confidence * 100:.2f}%"
        
        return PredictionResponse(
            prediction_class=prediction_class,
            prediction_label=f"{'🟩' if prediction_class == 1 else '🔴'} {label}",
            confidence_score=float(confidence),
            confidence_percentage=confidence_pct,
            message=f"Tumor classified as {label} with {confidence_pct} confidence"
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid input: {str(e)}")
    except Exception as e:
        import traceback
        error_msg = f"{type(e).__name__}: {str(e)}"
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Prediction error: {error_msg}")

@app.get("/model_info", tags=["Info"])
async def model_info():
    """Get model metadata and information"""
    return {
        "model_name": "Breast Cancer Detection MLP",
        "model_type": "Multi-Layer Perceptron (Neural Network)",
        "input_features": 30,
        "output_classes": 2,
        "classes": {
            "0": "Malignant",
            "1": "Benign"
        },
        "feature_categories": {
            "mean_measurements": 10,
            "error_measurements": 10,
            "worst_measurements": 10
        }
    }

@app.post("/predict_named", response_model=PredictionResponse, tags=["Prediction"])
async def predict_named(
    mean_radius: float, mean_texture: float, mean_perimeter: float,
    mean_area: float, mean_smoothness: float, mean_compactness: float,
    mean_concavity: float, mean_concave_points: float, mean_symmetry: float,
    mean_fractal_dimension: float,
    radius_error: float, texture_error: float, perimeter_error: float,
    area_error: float, smoothness_error: float, compactness_error: float,
    concavity_error: float, concave_points_error: float, symmetry_error: float,
    fractal_dimension_error: float,
    worst_radius: float, worst_texture: float, worst_perimeter: float,
    worst_area: float, worst_smoothness: float, worst_compactness: float,
    worst_concavity: float, worst_concave_points: float, worst_symmetry: float,
    worst_fractal_dimension: float
):
    """
    Make a prediction using named query parameters
    (Alternative endpoint for testing)
    """
    features = [
        mean_radius, mean_texture, mean_perimeter, mean_area, mean_smoothness,
        mean_compactness, mean_concavity, mean_concave_points, mean_symmetry,
        mean_fractal_dimension, radius_error, texture_error, perimeter_error,
        area_error, smoothness_error, compactness_error, concavity_error,
        concave_points_error, symmetry_error, fractal_dimension_error,
        worst_radius, worst_texture, worst_perimeter, worst_area,
        worst_smoothness, worst_compactness, worst_concavity,
        worst_concave_points, worst_symmetry, worst_fractal_dimension
    ]
    
    request = PredictionRequest(features=features)
    return await predict(request)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8888)
