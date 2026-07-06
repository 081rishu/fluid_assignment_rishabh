from pydantic import BaseModel, Field
from typing import List, Dict

class AgentRequest(BaseModel):
    request: str = Field(..., min_length=5, description="The document generation request.")

class AgentResponse(BaseModel):
    success: bool
    plan: List[str]
    reflection: Dict
    document_path: str
    message: str = "Document generated successfully."