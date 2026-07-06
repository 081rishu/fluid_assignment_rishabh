import logging
from domain.state import AgentState
from domain.planner import Planner
from domain.generator import ContentGenerator
from domain.reviewer import Reviewer
from infrastructure.llm_client import GeminiClient
from infrastructure.renderer import DocumentRenderer

logger = logging.getLogger("agent.application.orchestrator")

class AgentOrchestrator:
    def __init__(self):
        # Initialize dependencies
        self.llm_client = GeminiClient()
        self.planner = Planner(self.llm_client)
        self.generator = ContentGenerator(self.llm_client)
        self.reviewer = Reviewer(self.llm_client)
        self.renderer = DocumentRenderer()

    async def run_pipeline(self, request: str) -> AgentState:
        state = AgentState(user_request=request)
        
        # Step 1: Planning
        logger.info("Starting planning phase...")
        state.execution_plan = self.planner.generate_plan(state.user_request)
        
        # Step 2: Initial Drafting
        logger.info("Generating initial draft...")
        state.current_draft = self.generator.generate_draft(state.user_request, state.execution_plan)
        
        # Step 3: Reflection / Review
        logger.info("Running reflection module...")
        state.reflection_result = self.reviewer.evaluate(state.user_request, state.current_draft)
        
        # Step 4: Revision (capped at 1 iteration)
        if not state.reflection_result.get("approved", True):
            logger.info("Draft rejected by reflection module. Initiating targeted revision...")
            issues = state.reflection_result.get("issues", [])
            suggestions = state.reflection_result.get("suggestions", [])
            
            state.current_draft = self.generator.revise_draft(
                state.user_request, 
                state.current_draft, 
                issues, 
                suggestions
            )
            state.revision_count += 1
            logger.info("Revision complete.")
        else:
            logger.info("Draft approved on first pass.")

        # Step 5: Document Rendering
        logger.info("Rendering final Microsoft Word document...")
        state.final_document_path = self.renderer.render_docx(state.current_draft)
        
        logger.info(f"Pipeline execution finished. File saved to {state.final_document_path}")
        return state