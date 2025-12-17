"""
Healthcare Symptom Checker - LLM Integration
Google Gemini API integration for symptom analysis
"""

import google.generativeai as genai
import json
import logging
from typing import Optional
from app.config import settings
from app.schemas import LLMAnalysisResponse, Condition, Recommendation

logger = logging.getLogger(__name__)


class SymptomAnalyzer:
    """Analyzes symptoms using Google Gemini LLM"""
    
    def __init__(self):
        """Initialize the analyzer with API key"""
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is required")
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model_name = settings.LLM_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS
    
    def _build_prompt(
        self,
        symptoms: str,
        age: Optional[int] = None,
        gender: Optional[str] = None,
        duration: Optional[str] = None
    ) -> str:
        """
        Build the prompt for LLM analysis
        
        Args:
            symptoms: Description of symptoms
            age: Patient age (optional)
            gender: Patient gender (optional)
            duration: Duration of symptoms (optional)
        
        Returns:
            Formatted prompt string
        """
        info = f"Symptoms: {symptoms}"
        if age:
            info += f", Age: {age}"
        if gender:
            info += f", Gender: {gender}"
        if duration:
            info += f", Duration: {duration}"
        
        prompt = f"""You are a medical information assistant.
Your task is to analyze the patient information below and provide
POSSIBLE medical conditions and GENERAL next steps strictly for
EDUCATIONAL PURPOSES ONLY.
IMPORTANT RULES:
- Do NOT diagnose diseases.
- Do NOT prescribe medications or dosages.
- Do NOT use definitive language (avoid words like "certain", "definitely", "confirmed").
- Use calm, non-alarming, patient-friendly language.
- If symptoms suggest a possible medical emergency, clearly prioritize urgent care.
- Always include a medical safety disclaimer.

{info}

Respond with ONLY valid JSON (no markdown, no explanation):
{{
    "probable_conditions": [
        {{
            "condition": "Condition name",
            "confidence": "High/Medium/Low",
            "description": "Brief medical description",
            "symptoms_match": "How it relates to symptoms"
        }}
    ],
    "recommendations": [
        {{
            "priority": "Urgent/High/Medium/Low",
            "action": "Specific action to take",
            "reason": "Medical reason for this action"
        }}
    ],
    "important_notes": "Critical information",
    "disclaimer": "Educational purposes only - consult a healthcare provider"
}}"""
        
        return prompt
    
    def analyze(
        self,
        symptoms: str,
        age: Optional[int] = None,
        gender: Optional[str] = None,
        duration: Optional[str] = None
    ) -> Optional[LLMAnalysisResponse]:
        """
        Analyze symptoms using Google Gemini
        
        Args:
            symptoms: Symptom description
            age: Patient age (optional)
            gender: Patient gender (optional)
            duration: Symptom duration (optional)
        
        Returns:
            LLMAnalysisResponse object or None on error
        """
        try:
            prompt = self._build_prompt(symptoms, age, gender, duration)
            
            # Create model instance and generate content
            model = genai.GenerativeModel(self.model_name)
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.temperature,
                    max_output_tokens=self.max_tokens
                )
            )
            
            # Extract response content
            content = response.text.strip()
            logger.info(f"Raw response length: {len(content)}")
            
            # Remove markdown code blocks if present
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            # Find JSON boundaries
            json_start = content.find('{')
            json_end = content.rfind('}')
            
            if json_start >= 0 and json_end >= 0:
                json_str = content[json_start:json_end + 1]
                logger.info(f"Extracted JSON length: {len(json_str)}")
            else:
                json_str = content
            
            # Parse JSON
            try:
                data = json.loads(json_str)
                
                # Convert to Pydantic models
                conditions = [
                    Condition(**cond) 
                    for cond in data.get("probable_conditions", [])
                ]
                recommendations = [
                    Recommendation(**rec) 
                    for rec in data.get("recommendations", [])
                ]
                
                return LLMAnalysisResponse(
                    probable_conditions=conditions,
                    recommendations=recommendations,
                    important_notes=data.get("important_notes", ""),
                    disclaimer=data.get("disclaimer", "Educational purposes only - consult healthcare provider")
                )
            
            except json.JSONDecodeError as e:
                logger.warning(f"Failed to parse Gemini JSON response: {e}")
                # Return safe default response
                return LLMAnalysisResponse(
                    probable_conditions=[],
                    recommendations=[
                        Recommendation(
                            priority="High",
                            action="Consult a healthcare professional",
                            reason="Professional medical evaluation is needed for proper diagnosis"
                        )
                    ],
                    important_notes=content,
                    disclaimer="Educational purposes only - consult healthcare provider"
                )
        
        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}", exc_info=True)
            return None


# Create singleton instance
analyzer = SymptomAnalyzer()
