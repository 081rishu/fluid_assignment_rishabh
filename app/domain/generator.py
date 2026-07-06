from infrastructure.llm_client import GeminiClient
from prompts.templates import (
    GENERATOR_SYSTEM, format_generator_prompt,
    REVISION_SYSTEM, format_revision_prompt
)

class ContentGenerator:
    def __init__(self, llm_client: GeminiClient):
        self.llm = llm_client

    def generate_draft(self, request: str, plan: list[str]) -> str:
        prompt = format_generator_prompt(request, plan)
        return self.llm.generate(
            prompt=prompt,
            system_instruction=GENERATOR_SYSTEM
        )

    def revise_draft(self, request: str, draft: str, issues: list[str], suggestions: list[str]) -> str:
        prompt = format_revision_prompt(request, draft, issues, suggestions)
        return self.llm.generate(
            prompt=prompt,
            system_instruction=REVISION_SYSTEM
        )