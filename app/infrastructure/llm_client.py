import os
import logging
from typing import Type, Optional
from pydantic import BaseModel
from google import genai
from google.genai import types
from google.genai.errors import APIError

logger = logging.getLogger("agent.infrastructure.llm_client")

class GeminiClient:
    def __init__(self):
        # Explicitly load the API key from the environment
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set.")
        
        # Pass the key explicitly to the client initialization
        self.client = genai.Client(api_key=api_key)
        # Defaulting to the standard stable model for text/reasoning tasks
        self.default_model = "gemini-2.5-flash"

    def generate(
        self, 
        prompt: str, 
        system_instruction: Optional[str] = None,
        response_schema: Optional[Type[BaseModel]] = None,
        max_retries: int = 3
    ) -> str:
        """
        Sends a compilation request to the Gemini API with optional structured JSON schema enforcement.
        """
        config_params = {}
        
        if system_instruction:
            config_params["system_instruction"] = system_instruction
            
        if response_schema:
            config_params["response_mime_type"] = "application/json"
            config_params["response_schema"] = response_schema

        config = types.GenerateContentConfig(**config_params)

        for attempt in range(1, max_retries + 1):
            try:
                response = self.client.models.generate_content(
                    model=self.default_model,
                    contents=prompt,
                    config=config
                )
                
                if not response.text:
                    raise ValueError("Received empty response text from Gemini API.")
                    
                return response.text

            except APIError as e:
                logger.warning(f"Gemini API Error on attempt {attempt}/{max_retries}: {e}")
                if attempt == max_retries:
                    raise e
            except Exception as e:
                logger.error(f"Unexpected error during LLM generation: {e}")
                if attempt == max_retries:
                    raise e