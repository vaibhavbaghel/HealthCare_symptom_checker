# Healthcare Symptom Checker

A full-stack web application that analyzes patient symptoms and provides educational information about probable medical conditions using AI. This tool is designed for **educational purposes only** and should not replace professional medical advice.

---

## ⚠️ Medical Disclaimer

**This tool is for EDUCATIONAL PURPOSES ONLY** and does not constitute medical advice. It should not be used for diagnosing medical conditions or replacing professional medical advice. Always consult a qualified healthcare provider for proper diagnosis and treatment.

---

## Features

- **Symptom Analysis**: Input symptoms and receive analysis of probable conditions
- **Patient Context**: Include age, gender, and symptom duration for better contextual analysis
- **AI-Powered Analysis**: Uses Google Gemini API for intelligent analysis
- **RESTful API**: Well-documented API endpoints with automatic Swagger documentation
- **React Frontend**: User-friendly interface for symptom input and result display
- **CORS Enabled**: Secure cross-origin requests from frontend to backend

---

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **LLM Provider**: Google Generative AI (Gemini)
- **Server**: Uvicorn
- **Validation**: Pydantic
- **Configuration**: Python-dotenv

### Frontend
- **Framework**: React 18
- **HTTP Client**: Axios
- **Routing**: React Router v6

---

## Project Structure

```
HealthCare Symptom Checker/
├── backend/
│   ├── main.py                 # Application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── test_gemini.py          # Gemini API tests
│   └── app/
│       ├── __init__.py
│       ├── config.py           # Configuration settings
│       ├── llm.py              # LLM analysis logic
│       ├── main.py             # FastAPI app initialization
│       ├── routes.py           # API endpoints
│       └── schemas.py          # Pydantic request/response models
│
└── frontend/
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── App.js
        ├── App.css
        ├── index.js
        ├── index.css
        └── components/
            ├── SymptomForm.js   # Input form component
            ├── SymptomForm.css
            ├── ResultsDisplay.js # Results display component
            └── ResultsDisplay.css
```

---

## Installation & Setup

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file in the backend directory:
```
GEMINI_API_KEY=your_api_key_here
DEBUG=False
APP_NAME=Healthcare Symptom Checker
LLM_MODEL=gemini-pro
ALLOWED_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
```

5. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The application will open at `http://localhost:3000`

---

## API Endpoints

### 1. **Health Check** (GET)
Verify the API is running.

**Endpoint:**
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "message": "Healthcare Symptom Checker API is running"
}
```

---

### 2. **Analyze Symptoms** (POST) ⭐
The main endpoint for symptom analysis.

**Endpoint:**
```
POST /analyze-symptoms
```

**Request Body:**
```json
{
  "symptoms": "I have a persistent dry cough for 3 days, sore throat, and mild fever",
  "age": 35,
  "gender": "Male",
  "duration": "3 days"
}
```

**Request Parameters:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `symptoms` | string | Yes | Detailed description of symptoms (1-2000 characters) |
| `age` | integer | No | Patient age (0-150) |
| `gender` | string | No | Patient gender (Male/Female/Other/Prefer not to say) |
| `duration` | string | No | How long symptoms have persisted (max 500 characters) |

**Response:**
```json
{
  "disclaimer": "⚠️ MEDICAL DISCLAIMER: This tool is for EDUCATIONAL PURPOSES ONLY...",
  "timestamp": "2024-12-17T10:30:45.123456",
  "analysis": {
    "possible_conditions": [
      {
        "condition": "Common Cold",
        "confidence": "High",
        "description": "Viral infection affecting upper respiratory tract..."
      },
      {
        "condition": "Influenza",
        "confidence": "Medium",
        "description": "Systemic viral infection with respiratory symptoms..."
      }
    ],
    "recommendations": "Please consult a healthcare provider if symptoms persist beyond 7 days...",
    "severity_level": "Mild"
  }
}
```

**Status Codes:**
- `200 OK` - Successful analysis
- `400 Bad Request` - Invalid input (e.g., empty symptoms)
- `500 Internal Server Error` - Server error during analysis

**Example Request using cURL:**
```bash
curl -X POST "http://localhost:8000/analyze-symptoms" \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "headache and fever",
    "age": 30,
    "gender": "Female",
    "duration": "2 days"
  }'
```

**Example Request using Python:**
```python
import requests

url = "http://localhost:8000/analyze-symptoms"
payload = {
    "symptoms": "persistent cough and sore throat",
    "age": 28,
    "gender": "Male",
    "duration": "3 days"
}
response = requests.post(url, json=payload)
print(response.json())
```

---

### 3. **Test Gemini API** (GET)
Debug endpoint to test Gemini API connection.

**Endpoint:**
```
GET /test-gemini
```

**Response:**
```json
{
  "status": "success",
  "message": "API working with model: gemini-pro",
  "available_models": ["models/gemini-pro"],
  "current_model": "gemini-pro",
  "test_response": "Hello! How can I assist you today?"
}
```

---

## API Documentation

Interactive API documentation is available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## Environment Variables

Create a `.env` file in the backend directory:

```
# API Configuration
GEMINI_API_KEY=your_google_gemini_api_key_here
DEBUG=False
APP_NAME=Healthcare Symptom Checker
LLM_MODEL=gemini-pro

# CORS Configuration
ALLOWED_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
```

---

## Usage Example

### Web Interface

1. Start both backend and frontend servers
2. Open `http://localhost:3000` in your browser
3. Enter your symptoms in the form
4. Optionally provide age, gender, and symptom duration
5. Click "Analyze Symptoms"
6. View the analysis results with probable conditions and recommendations

### Programmatic Usage

```python
import requests

API_URL = "http://localhost:8000/analyze-symptoms"

symptoms_data = {
    "symptoms": "I have been experiencing dizziness and shortness of breath",
    "age": 45,
    "gender": "Female",
    "duration": "1 week"
}

try:
    response = requests.post(API_URL, json=symptoms_data)
    response.raise_for_status()
    
    results = response.json()
    print(f"Analysis: {results['analysis']}")
    print(f"Timestamp: {results['timestamp']}")
    print(f"Disclaimer: {results['disclaimer']}")
    
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
```

---

## Error Handling

The API returns error responses in the following format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

Common errors:
- **400 Bad Request**: Invalid input (empty symptoms, invalid gender, etc.)
- **500 Internal Server Error**: Backend processing error or API connection failure

---

## Development

### Running Tests

```bash
cd backend
python test_gemini.py
```

### Logging

Logs are configured in the backend. Enable debug logging by setting `DEBUG=True` in the `.env` file.

---

## Important Notes

1. **Educational Use Only**: This application is designed for learning purposes and should not be used for actual medical diagnosis.
2. **API Key Required**: You must have a valid Google Gemini API key to use this application.
3. **Always Consult Professionals**: Users should always consult qualified healthcare providers for medical advice.
4. **Data Privacy**: Be mindful of health data privacy when deploying this application.

---

## License

This project is provided as-is for educational purposes.

---

## Support

For issues or questions, please review the API documentation at `/docs` or `/redoc` endpoints.

---

**Last Updated**: December 2024
