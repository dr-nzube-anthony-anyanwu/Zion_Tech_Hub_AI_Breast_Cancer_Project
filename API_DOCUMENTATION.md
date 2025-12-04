# Zion Tech Hub AI - Breast Cancer Detection API Documentation

## Quick Start

The API is running on **http://localhost:8888**

### Interactive API Documentation (Swagger UI)
- **Swagger UI**: http://localhost:8888/docs
- **ReDoc**: http://localhost:8888/redoc

Visit these URLs in your browser to explore and test all API endpoints interactively!

---

## API Endpoints

### 1. Health Check
**Endpoint:** `GET /health`

**Description:** Check if the API is running and models are loaded

**URL:** `http://localhost:8888/health`

**Response:**
```json
{
  "status": "healthy",
  "message": "API and models are ready for predictions"
}
```

**Example:**
```bash
curl http://localhost:8888/health
```

---

### 2. API Info
**Endpoint:** `GET /`

**Description:** Get general API information and available endpoints

**URL:** `http://localhost:8888/`

**Response:**
```json
{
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
```

---

### 3. Model Information
**Endpoint:** `GET /model_info`

**Description:** Get details about the ML model

**URL:** `http://localhost:8888/model_info`

**Response:**
```json
{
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
```

---

### 4. Make Prediction (Main Endpoint)
**Endpoint:** `POST /predict`

**Description:** Send 30 tumor measurement features and get a classification prediction

**URL:** `http://localhost:8888/predict`

**Request Method:** `POST`

**Content-Type:** `application/json`

**Request Body:**
```json
{
  "features": [
    12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062,
    0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035,
    13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075
  ]
}
```

**Response (Success - Status 200):**
```json
{
  "prediction_class": 1,
  "prediction_label": "🟩 Benign",
  "confidence_score": 0.95,
  "confidence_percentage": "95.00%",
  "message": "Tumor classified as Benign with 95.00% confidence"
}
```

**Response (Error - Invalid input):**
```json
{
  "detail": "Invalid input: Expected 30 features, got 28"
}
```

**Example using Python:**
```python
import requests
import json

url = "http://localhost:8888/predict"
features = [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062,
            0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035,
            13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075]

payload = {"features": features}
response = requests.post(url, json=payload)
result = response.json()
print(json.dumps(result, indent=2))
```

**Example using cURL:**
```bash
curl -X POST http://localhost:8888/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062, 0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035, 13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075]}'
```

**Example using JavaScript/Fetch:**
```javascript
const features = [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062,
                  0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035,
                  13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075];

fetch('http://localhost:8888/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({ features })
})
.then(response => response.json())
.then(data => console.log(data));
```

---

### 5. Make Prediction (Named Parameters - For Testing)
**Endpoint:** `POST /predict_named`

**Description:** Alternative endpoint using query parameters (useful for quick testing)

**URL:** `http://localhost:8888/predict_named`

**Query Parameters:** (30 parameters for each feature)
- `mean_radius`, `mean_texture`, `mean_perimeter`, `mean_area`, `mean_smoothness`
- `mean_compactness`, `mean_concavity`, `mean_concave_points`, `mean_symmetry`, `mean_fractal_dimension`
- `radius_error`, `texture_error`, `perimeter_error`, `area_error`, `smoothness_error`
- `compactness_error`, `concavity_error`, `concave_points_error`, `symmetry_error`, `fractal_dimension_error`
- `worst_radius`, `worst_texture`, `worst_perimeter`, `worst_area`, `worst_smoothness`
- `worst_compactness`, `worst_concavity`, `worst_concave_points`, `worst_symmetry`, `worst_fractal_dimension`

**Example URL:**
```
http://localhost:8888/predict_named?mean_radius=12.5&mean_texture=18.3&mean_perimeter=78.9&mean_area=490.5&mean_smoothness=0.098&mean_compactness=0.085&mean_concavity=0.045&mean_concave_points=0.032&mean_symmetry=0.175&mean_fractal_dimension=0.062&radius_error=0.35&texture_error=0.82&perimeter_error=2.45&area_error=28.5&smoothness_error=0.0065&compactness_error=0.015&concavity_error=0.018&concave_points_error=0.0055&symmetry_error=0.0125&fractal_dimension_error=0.0035&worst_radius=13.8&worst_texture=22.5&worst_perimeter=85.2&worst_area=560.8&worst_smoothness=0.128&worst_compactness=0.115&worst_concavity=0.065&worst_concave_points=0.045&worst_symmetry=0.210&worst_fractal_dimension=0.075
```

---

## Feature Order (30 Features Required)

The features must be provided in this exact order:

1. mean_radius
2. mean_texture
3. mean_perimeter
4. mean_area
5. mean_smoothness
6. mean_compactness
7. mean_concavity
8. mean_concave_points
9. mean_symmetry
10. mean_fractal_dimension
11. radius_error
12. texture_error
13. perimeter_error
14. area_error
15. smoothness_error
16. compactness_error
17. concavity_error
18. concave_points_error
19. symmetry_error
20. fractal_dimension_error
21. worst_radius
22. worst_texture
23. worst_perimeter
24. worst_area
25. worst_smoothness
26. worst_compactness
27. worst_concavity
28. worst_concave_points
29. worst_symmetry
30. worst_fractal_dimension

---

## Response Fields

### Prediction Response
- **prediction_class** (integer): 0 = Malignant, 1 = Benign
- **prediction_label** (string): Human-readable label with emoji
- **confidence_score** (float): Confidence between 0.0 and 1.0
- **confidence_percentage** (string): Confidence as percentage string
- **message** (string): Full prediction message

---

## Error Handling

### Possible HTTP Status Codes

| Status Code | Description |
|------------|-------------|
| 200 | Successful prediction |
| 400 | Bad request (invalid features format or wrong count) |
| 503 | Service unavailable (models not loaded) |
| 500 | Internal server error (prediction failed) |

### Error Response Example
```json
{
  "detail": "Invalid input: Expected 30 features, got 28"
}
```

---

## Testing the API

### Option 1: Swagger UI (Recommended)
1. Open browser to **http://localhost:8888/docs**
2. Click on the `/predict` endpoint
3. Click "Try it out"
4. Enter the features in JSON format
5. Click "Execute"

### Option 2: ReDoc
- Visit **http://localhost:8888/redoc** for a beautiful alternative documentation view

### Option 3: Command Line (cURL)
```bash
curl -X POST http://localhost:8888/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062, 0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035, 13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075]}'
```

### Option 4: Python Requests
```python
import requests

response = requests.post(
    'http://localhost:8888/predict',
    json={'features': [12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062, 0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035, 13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075]}
)
print(response.json())
```

### Option 5: Streamlit Frontend
- Open **http://localhost:8502** to use the interactive web interface
- Enter measurements in the sidebar
- Click "Make Prediction"

---

## CORS Configuration

The API has CORS enabled for all origins, allowing requests from:
- Web applications on different domains
- Streamlit frontend
- Any client application

---

## Default Test Values

Default benign tumor values (pre-filled in the Streamlit app):
```json
{
  "features": [
    12.5, 18.3, 78.9, 490.5, 0.098, 0.085, 0.045, 0.032, 0.175, 0.062,
    0.35, 0.82, 2.45, 28.5, 0.0065, 0.015, 0.018, 0.0055, 0.0125, 0.0035,
    13.8, 22.5, 85.2, 560.8, 0.128, 0.115, 0.065, 0.045, 0.210, 0.075
  ]
}
```

---

## Architecture

### Services Running
- **FastAPI Backend**: http://localhost:8888
- **Streamlit Frontend**: http://localhost:8502

### File Structure
- `api.py` - FastAPI application with prediction endpoints
- `app.py` - Streamlit frontend that calls the API
- `best_mlp.keras` - Pre-trained ML model
- `scaler.joblib` - Pre-fitted data scaler
- `requirements.txt` - Python dependencies

---

## Support & Documentation

- **Full API Docs**: http://localhost:8888/docs
- **Alternative Docs**: http://localhost:8888/redoc
- **API Info**: http://localhost:8888/

For more information, visit the project repository:
https://github.com/dr-nzube-anthony-anyanwu/Zion_Tech_Hub_AI_Breast_Cancer_Project
