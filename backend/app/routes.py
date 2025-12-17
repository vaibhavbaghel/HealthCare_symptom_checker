"""
Healthcare Symptom Checker - API Routes
All API endpoints
"""

from fastapi import APIRouter, HTTPException, status
from datetime import datetime
import logging

from app.config import settings
from app.schemas import (
    SymptomAnalysisRequest,
    SymptomAnalysisResponse,
    HealthCheckResponse,
    ErrorResponse
)
from app.llm import analyzer

logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

# Medical Disclaimer
DISCLAIMER = """⚠️ MEDICAL DISCLAIMER:
This tool is for EDUCATIONAL PURPOSES ONLY and does not constitute medical advice.
It should not be used for diagnosing medical conditions or replacing professional medical advice.
Always consult a qualified healthcare provider for proper diagnosis and treatment."""


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    summary="Health Check",
    tags=["Health"]
)
def health_check():
    """
    Health check endpoint to verify API is running
    
    Returns:
        HealthCheckResponse with status
    """
    return HealthCheckResponse(
        status="healthy",
        message="Healthcare Symptom Checker API is running"
    )


@router.get(
    "/test-gemini",
    tags=["Debug"]
)
def test_gemini():
    """Test Gemini API connection and list available models"""
    try:
        import google.generativeai as genai
        genai.configure(api_key=settings.GEMINI_API_KEY)
        
        # List available models
        available_models = []
        for model in genai.list_models():
            if 'generateContent' in model.supported_generation_methods:
                available_models.append(model.name)
        
        logger.info(f"Available models: {available_models}")
        
        if not available_models:
            return {
                "status": "error",
                "message": "No models available. Check your API key.",
                "current_model": settings.LLM_MODEL
            }
        
        # Try the first available model
        first_model = available_models[0].split('/')[-1]
        model = genai.GenerativeModel(first_model)
        response = model.generate_content("Say hello")
        
        return {
            "status": "success",
            "message": f"API working with model: {first_model}",
            "available_models": available_models,
            "current_model": settings.LLM_MODEL,
            "test_response": response.text[:50]
        }
    except Exception as e:
        logger.error(f"Gemini test error: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "error": str(e),
            "current_model": settings.LLM_MODEL
        }


@router.post(
    "/analyze-symptoms",
    response_model=SymptomAnalysisResponse,
    summary="Analyze Symptoms",
    tags=["Analysis"],
    status_code=status.HTTP_200_OK,
    responses={
        400: {"model": ErrorResponse, "description": "Bad request"},
        500: {"model": ErrorResponse, "description": "Server error"}
    }
)
def analyze_symptoms(
    request: SymptomAnalysisRequest
):
    """
    Analyze symptoms and return probable conditions
    
    Args:
        request: SymptomAnalysisRequest with symptom details
    
    Returns:
        SymptomAnalysisResponse with analysis results
    
    Raises:
        HTTPException: If analysis fails
    """
    try:
        # Validate input
        if not request.symptoms or not request.symptoms.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Symptoms field cannot be empty"
            )
        
        logger.info(f"Analyzing symptoms: {request.symptoms[:50]}...")
        
        # Analyze using LLM
        analysis = analyzer.analyze(
            symptoms=request.symptoms,
            age=request.age,
            gender=request.gender,
            duration=request.duration
        )
        
        if not analysis:
            logger.error("LLM analysis failed - analyzer returned None")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to analyze symptoms. Please try again."
            )
        
        # Return response
        return SymptomAnalysisResponse(
            disclaimer=DISCLAIMER,
            timestamp=datetime.utcnow().isoformat(),
            analysis=analysis
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in analyze_symptoms: {str(e)}", exc_info=True)
        error_detail = str(e) if settings.DEBUG else "Internal server error"
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_detail
        )
