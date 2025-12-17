"""
Healthcare Symptom Checker - Pydantic Schemas
Request/Response validation schemas
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime


# Request Schemas
class SymptomAnalysisRequest(BaseModel):
    """Schema for symptom analysis request"""
    symptoms: str = Field(..., min_length=1, max_length=2000, description="Symptom description")
    age: Optional[int] = Field(None, ge=0, le=150, description="Patient age")
    gender: Optional[str] = Field(None, description="Patient gender")
    duration: Optional[str] = Field(None, max_length=500, description="Symptom duration")
    
    @field_validator('symptoms')
    @classmethod
    def validate_symptoms(cls, v):
        """Validate symptoms field"""
        if not v or not v.strip():
            raise ValueError('Symptoms cannot be empty')
        return v.strip()
    
    @field_validator('gender')
    @classmethod
    def validate_gender(cls, v):
        """Validate gender field"""
        if v and v not in ['Male', 'Female', 'Other', 'Prefer not to say']:
            raise ValueError('Invalid gender')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "symptoms": "I have a persistent dry cough for 3 days, sore throat, and mild fever",
                "age": 35,
                "gender": "Male",
                "duration": "3 days"
            }
        }


# LLM Response Models
class Condition(BaseModel):
    """Model for probable medical condition"""
    condition: str
    confidence: str = Field(..., description="Low/Medium/High")
    description: str
    symptoms_match: str


class Recommendation(BaseModel):
    """Model for medical recommendation"""
    priority: str = Field(..., description="Urgent/High/Medium/Low")
    action: str
    reason: str


class LLMAnalysisResponse(BaseModel):
    """Model for LLM analysis response"""
    probable_conditions: List[Condition]
    recommendations: List[Recommendation]
    important_notes: str
    disclaimer: str = "Educational purposes only - consult healthcare provider"


# API Response Models
class SymptomAnalysisResponse(BaseModel):
    """Complete response for symptom analysis"""
    disclaimer: str
    timestamp: str
    analysis: LLMAnalysisResponse


class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    message: str


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    detail: Optional[str] = None
    status_code: int
