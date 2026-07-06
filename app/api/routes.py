from fastapi import APIRouter, HTTPException
from api.schemas import AgentRequest, AgentResponse
from application.orchestrator import AgentOrchestrator

router = APIRouter()

@router.post("/agent", response_model=AgentResponse)
async def generate_document(payload: AgentRequest):
    try:
        # Initialize the orchestrator (we will build this next)
        orchestrator = AgentOrchestrator()
        
        # Run the autonomous pipeline
        final_state = await orchestrator.run_pipeline(payload.request)
        
        return AgentResponse(
            success=True,
            plan=final_state.execution_plan,
            reflection=final_state.reflection_result,
            document_path=final_state.final_document_path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))