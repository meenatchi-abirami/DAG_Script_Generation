from fastapi import APIRouter
from ..models.schemas import ValidateRequest, ValidateResponse
from ..services.validator import validate_code

router = APIRouter()


@router.post("/", response_model=ValidateResponse)
def validate(req: ValidateRequest):
    result = validate_code(req.dag_code)
    return result
from fastapi import APIRouter
from ..models.schemas import ValidateRequest, ValidateResponse
from ..services.validator import validate_code

router = APIRouter()


@router.post("/", response_model=ValidateResponse)
def validate(req: ValidateRequest):
    result = validate_code(req.dag_code)
    return result
