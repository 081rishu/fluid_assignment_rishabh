import json
from pydantic import BaseModel
from typing import List
from infrastructure.llm_client import GeminiClient
from prompts.templates import PLANNER_SYSTEM, format_planner_prompt

class PlanSchema(BaseModel):
    steps: List[str]

class Planner:
    def __init__(self, llm_client: GeminiClient):
        self.llm = llm_client

    def generate_plan(self, request: str) -> List[str]:
        prompt = format_planner_prompt(request)
        
        response_text = self.llm.generate(
            prompt=prompt,
            system_instruction=PLANNER_SYSTEM,
            response_schema=PlanSchema
        )
        
        # Parse the JSON string returned by Gemini into our list
        try:
            plan_data = json.loads(response_text)
            return plan_data.get("steps", [])
        except json.JSONDecodeError:
            return ["Fallback step: Generate the document based on the request."]