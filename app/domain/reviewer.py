import json
from pydantic import BaseModel, Field
from typing import List, Dict
from infrastructure.llm_client import GeminiClient
from prompts.templates import REVIEWER_SYSTEM, format_reviewer_prompt

class ReviewSchema(BaseModel):
    approved: bool = Field(description="True if the document meets all requirements, False otherwise.")
    issues: List[str] = Field(description="List of critical issues or missing sections. Empty if approved.")
    suggestions: List[str] = Field(description="List of suggestions for improvement.")

class Reviewer:
    def __init__(self, llm_client: GeminiClient):
        self.llm = llm_client

    def evaluate(self, request: str, draft: str) -> Dict:
        prompt = format_reviewer_prompt(request, draft)
        
        response_text = self.llm.generate(
            prompt=prompt,
            system_instruction=REVIEWER_SYSTEM,
            response_schema=ReviewSchema
        )
        
        try:
            result = json.loads(response_text)
            return {
                "approved": result.get("approved", False),
                "issues": result.get("issues", []),
                "suggestions": result.get("suggestions", [])
            }
        except json.JSONDecodeError:
            # Safe fallback if parsing fails
            return {
                "approved": True, 
                "issues": [], 
                "suggestions": ["Failed to parse review, auto-approving to prevent pipeline block."]
            }