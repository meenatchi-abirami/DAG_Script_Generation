from fastapi import APIRouter, Depends
from ..models.schemas import GenerateRequest, GenerateResponse
from ..services.agent import get_agent

router = APIRouter()


@router.post("/", response_model=GenerateResponse)
async def generate(req: GenerateRequest, agent=Depends(get_agent)):
    dag_code, metadata = await agent.generate_dag(req)
    validation = await agent.validate_code(dag_code)
    return GenerateResponse(dag_code=dag_code, metadata=metadata, validation=validation)
