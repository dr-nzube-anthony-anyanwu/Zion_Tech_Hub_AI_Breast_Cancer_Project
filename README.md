# Zion Tech Hub AI - Breast Cancer Detection System

An advanced machine learning web application that predicts whether a breast cancer tumor is benign or malignant based on diagnostic measurements. Built with **Streamlit** frontend, **FastAPI** backend, containerized with **Docker**, and powered by a trained Multi-Layer Perceptron (MLP) neural network.

## 🎯 Features

### Core Features
- **30 Diagnostic Features** - Analyzes mean, error, and worst measurements of cell nuclei
- **MLP Neural Network** - State-of-the-art machine learning model using TensorFlow/Keras
- **Real-time Predictions** - Instant tumor classification with confidence scores
- **Professional UI** - Clean, modern interface with healthcare-focused design (#3370E7 brand color)
- **Easy Testing** - Pre-filled default values for quick testing
- **Clear Button** - Reset all values with one click
- **Responsive Design** - Works seamlessly on different screen sizes

### Modern Architecture
- **Microservices** - Separate API and frontend services
- **Docker Containerization** - Deploy anywhere with consistent environment
- **Reverse Proxy** - Nginx load balancing and routing
- **RESTful API** - FastAPI with interactive documentation
- **Health Checks** - Automatic service health monitoring
- **CORS Enabled** - Secure cross-origin requests

## 🚀 Quick Start

### Prerequisites
- **Option 1 (Docker):** Docker & Docker Compose installed
- **Option 2 (Local):** Python 3.11 or later, pip, Git

### Option 1: Run with Docker (Recommended)

1. Clone the repository:
```bash
git clone https://github.com/dr-nzube-anthony-anyanwu/Zion_Tech_Hub_AI_Breast_Cancer_Project.git
cd Zion_Tech_Hub_AI_Breast_Cancer_Project
```

2. Start all services:
```bash
docker-compose up
```

3. Access the application:
- **Streamlit UI:** http://localhost:8502
- **API Docs:** http://localhost:8888/docs
- **API Health:** http://localhost:8888/health
- **Nginx Proxy:** http://localhost

The application will be fully functional with all three services (API, Streamlit, Nginx) running.

### Option 2: Run Locally (Development)

1. Clone the repository:
```bash
git clone https://github.com/dr-nzube-anthony-anyanwu/Zion_Tech_Hub_AI_Breast_Cancer_Project.git
cd Zion_Tech_Hub_AI_Breast_Cancer_Project
```

2. Create a virtual environment:
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the API (in one terminal):
```bash
python api.py
# API runs on http://localhost:8888
```

5. Start Streamlit (in another terminal):
```bash
streamlit run app.py --server.port 8502
# Opens at http://localhost:8502
```

## 📖 How to Use

### Making a Prediction

1. **Open the Application** - Navigate to http://localhost:8502 (or http://localhost)
2. **Select Tab** - Choose "Prediction" tab
3. **Input Values** - Enter 30 diagnostic measurements or use pre-filled defaults
4. **Make Prediction** - Click "Make Prediction" button
5. **View Results** - See classification (Benign/Malignant) with confidence score

### Using the API Directly

#### Health Check
```bash
curl http://localhost:8888/health
```
Response:
```json
{
  "status": "healthy",
  "message": "API and models are ready for predictions"
}
```

#### Make Prediction
```bash
curl -X POST http://localhost:8888/predict \
  -H "Content-Type: application/json" \
  -d '{
    "features": [
      17.99, 10.38, 122.8, 1001, 0.1184, 0.2776, 0.3001, 0.1471, 0.2419, 0.07871,
      1.095, 0.905, 8.589, 153.4, 0.006399, 0.04904, 0.05373, 0.01587, 0.03039, 0.006193,
      25.38, 17.33, 184.6, 2019, 0.162, 0.664, 0.7119, 0.2654, 0.4601, 0.1189
    ]
  }'
```

Response:
```json
{
  "prediction": "Malignant",
  "confidence": 0.95,
  "probability": 0.9512,
  "message": "Prediction generated successfully"
}
```

#### API Documentation
Visit http://localhost:8888/docs for interactive Swagger documentation

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────┐
│           Docker Container Network                  │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │   API Service    │  │ Frontend Service │        │
│  │  (8888:8888)     │  │  (8502:8502)     │        │
│  │                  │  │                  │        │
│  │ FastAPI +        │  │ Streamlit +      │        │
│  │ Uvicorn          │  │ Python           │        │
│  │                  │  │                  │        │
│  │ ✅ Models Ready  │  │ ✅ UI Ready      │        │
│  │ ✅ Health Check  │  │ ✅ Calls API     │        │
│  └────────┬─────────┘  └────────┬─────────┘        │
│           │                     │                   │
│           └──────────┬──────────┘                   │
│                      │                              │
│            ┌─────────▼─────────┐                   │
│            │  Nginx Reverse    │                   │
│            │    Proxy (80)     │                   │
│            │                   │                   │
│            │ Routing & Load    │                   │
│            │   Balancing       │                   │
│            └───────────────────┘                   │
└─────────────────────────────────────────────────────┘
                        ↓
                  Host Machine
          (localhost:8502, localhost:8888, localhost)
```

### Ports

| Service | Port | URL | Purpose |
|---------|------|-----|---------|
| **API** | 8888 | http://localhost:8888 | FastAPI backend with ML model |
| **Streamlit** | 8502 | http://localhost:8502 | Web interface |
| **Nginx** | 80 | http://localhost | Reverse proxy & routing |

## 📊 Input Features (30 Total)

### Feature Categories

- **Mean Measurements (10)** - Average cell nuclei values
- **Error Measurements (10)** - Standard error values  
- **Worst Measurements (10)** - Most abnormal cell characteristics

### Feature Details

Each category includes:
1. Radius - Average distance from center to perimeter
2. Texture - Standard deviation of gray-scale values
3. Perimeter - Average length of outer boundary
4. Area - Average size of core tumor
5. Smoothness - Local variation in radius lengths
6. Compactness - Perimeter² / Area - 1.0
7. Concavity - Severity of concave portions
8. Concave Points - Number of concave portions
9. Symmetry - Symmetry of core tumor
10. Fractal Dimension - "Coastline approximation" - 1

## 🤖 Model Details

| Detail | Value |
|--------|-------|
| **Model Type** | Multi-Layer Perceptron (MLP) Neural Network |
| **Framework** | TensorFlow/Keras |
| **Input Features** | 30 diagnostic measurements |
| **Output** | Binary Classification (Benign/Malignant) |
| **Model File** | `best_mlp.keras` (trained weights) |
| **Scaler File** | `scaler.joblib` (feature normalization) |
| **Accuracy** | High precision binary classifier |

## 📁 Project Structure

```
breast_cancer/
├── app.py                           # Streamlit frontend application
├── api.py                           # FastAPI backend application
├── best_mlp.keras                   # Trained ML model
├── scaler.joblib                    # Feature scaler
├── requirements.txt                 # Python dependencies
├── Dockerfile                       # Docker image definition
├── docker-compose.yml               # Multi-container orchestration
├── nginx.conf                       # Nginx reverse proxy config
├── README.md                        # This file
├── API_DOCUMENTATION.md             # Complete API reference
├── IMPLEMENTATION_PLAN.md           # Development progress tracking
└── DOCKER_SYNC_VERIFICATION.md      # Docker verification report
```

## 📦 Dependencies

### Core Packages
- **streamlit** (1.28.0+) - Web framework for frontend
- **fastapi** (0.104.0+) - REST API framework
- **uvicorn** (0.24.0+) - ASGI server
- **tensorflow** (2.13.0+) - Neural network framework
- **scikit-learn** (1.3.0+) - ML utilities & scaling
- **pandas** (2.0.0+) - Data manipulation
- **numpy** (1.24.0+) - Numerical operations
- **pydantic** (2.0.0+) - Data validation
- **requests** (2.31.0+) - HTTP client
- **joblib** (1.3.0+) - Model persistence

## 🔧 Configuration

### Environment Variables

#### Dockerfile
```dockerfile
ENV STREAMLIT_SERVER_PORT=8502
ENV API_URL=http://localhost:8888
```

#### docker-compose.yml
```yaml
environment:
  - STREAMLIT_SERVER_PORT=8502
  - API_URL=http://api:8888
```

### API Configuration

- **Host:** 0.0.0.0
- **Port:** 8888
- **Health Check:** `/health` endpoint (HTTP 200)
- **Documentation:** `/docs` (Swagger UI)

### Streamlit Configuration

- **Port:** 8502
- **Theme:** Light/Dark (auto-detect)
- **API Endpoint:** http://api:8888 (Docker) or localhost:8888 (local)

## ⚕️ Important Medical Disclaimer

**This AI system is a diagnostic support tool only and NOT a substitute for professional medical advice.** 

- Results should be reviewed by qualified healthcare professionals
- Never rely solely on this system for medical decisions
- Always consult with certified medical practitioners
- This tool assists but does not replace professional diagnosis

## 🐳 Docker Commands

### Build Docker Image
```bash
docker build -t zion-tech-cancer-detection:latest .
```

### Start All Services
```bash
docker-compose up
```

### Start Services in Background
```bash
docker-compose up -d
```

### View Service Status
```bash
docker-compose ps
```

### View Service Logs
```bash
docker-compose logs -f zion-tech-api
docker-compose logs -f zion-tech-streamlit
```

### Stop All Services
```bash
docker-compose down
```

### Clean Up Docker Resources
```bash
docker-compose down -v
```

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **README.md** | Project overview & quick start (this file) |
| **API_DOCUMENTATION.md** | Complete API reference & endpoints |
| **IMPLEMENTATION_PLAN.md** | Development history & progress tracking |
| **DOCKER_SYNC_VERIFICATION.md** | Docker configuration verification report |

## 🌐 Deployment Options

### Local Development
```bash
# Run both services locally
python api.py              # Terminal 1
streamlit run app.py       # Terminal 2
```

### Docker Compose (Recommended)
```bash
docker-compose up
```

### Cloud Deployment (Future)
- Docker Hub: Push image to registry
- AWS ECS: Container orchestration
- Google Cloud Run: Serverless containers
- Azure Container Instances: Managed containers

## 🔐 Security Features

- ✅ CORS enabled for secure cross-origin requests
- ✅ Health checks for service monitoring
- ✅ Input validation with Pydantic
- ✅ Error handling and logging
- ✅ Model signature verification
- ✅ Containerization for isolation

## 📊 Recent Updates (Phase 3)

### Docker Deployment Complete ✅
- Docker image built and tested
- docker-compose fully operational
- All 3 services running (API, Streamlit, Nginx)
- API health checks passing
- Nginx reverse proxy configured
- 25.53GB Docker cache cleaned for performance

### Changes Made
- ✅ Dockerfile: Port updates (8000→8888, 8501→8502)
- ✅ docker-compose.yml: Service configuration synchronized
- ✅ nginx.conf: Reverse proxy routes updated
- ✅ API: Running on port 8888 with health checks
- ✅ Streamlit: Running on port 8502 with API integration

## 📞 Support & Contact

For issues, questions, or contributions:
- **Repository:** https://github.com/dr-nzube-anthony-anyanwu/Zion_Tech_Hub_AI_Breast_Cancer_Project
- **Issues:** GitHub Issues page
- **Organization:** Zion Tech Hub

## 👥 Authors

**Dr. Nzube Anthony Anyanwu** - Lead Developer  
**Mr. John Eze** - Co-Developer  
**GitHub Copilot** - Documentation & Automation

## 📄 License

MIT License - See LICENSE file for details

## 🎨 Branding

**Zion Tech Hub** - Advancing healthcare through innovative AI and machine learning  
**Brand Color:** #3370E7  
**Mission:** Transform healthcare diagnostics with intelligent AI systems

## 🔗 Resources

- **Dataset:** [UCI Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/ml/datasets/breast+cancer+wisconsin+(diagnostic))
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **Streamlit Docs:** https://docs.streamlit.io/
- **Docker Docs:** https://docs.docker.com/
- **TensorFlow/Keras:** https://www.tensorflow.org/

---

**Last Updated:** December 4, 2025 (22:50 UTC)  
**Status:** ✅ Active & Well-Maintained  
**Version:** 2.0 (Phase 3 Complete - Docker Deployment)  
**Next:** Cloud deployment preparation & additional model improvements
