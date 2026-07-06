from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class AgentState(BaseModel):
    user_request: str = Field(..., description="The original natural language request from the user.")
    execution_plan: List[str] = Field(default_factory=list, description="The steps the agent will take.")
    current_draft: str = Field(default="", description="The working text of the document.")
    
    # Reflection tracking
    reflection_result: Dict = Field(default_factory=dict, description="Feedback from the reflection module.")
    revision_count: int = Field(default=0, description="Number of times the document has been revised.")
    
    # Final output
    final_document_path: str = Field(default="", description="Local path to the generated .docx file.")