from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class TaskSpec(BaseModel):
    id: str
    name: Optional[str]
    type: Optional[str]
    params: Optional[Dict[str, Any]] = None


class GenerateRequest(BaseModel):
    description: str
    tasks: Optional[List[TaskSpec]] = None
    dependencies: Optional[List[List[str]]] = None
    schedule: Optional[Dict[str, str]] = None
    options: Optional[Dict[str, Any]] = None


class ValidationResult(BaseModel):
    syntax_ok: bool
    errors: List[str] = []
    warnings: List[str] = []


class GenerateResponse(BaseModel):
    dag_code: str
    metadata: Optional[Dict[str, Any]] = None
    validation: ValidationResult


class ValidateRequest(BaseModel):
    dag_code: str


class ValidateResponse(ValidationResult):
    pass
from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class TaskSpec(BaseModel):
    id: str
    name: Optional[str]
    type: Optional[str]
    params: Optional[Dict[str, Any]] = None


class GenerateRequest(BaseModel):
    description: str
    tasks: Optional[List[TaskSpec]] = None
    dependencies: Optional[List[List[str]]] = None
    schedule: Optional[Dict[str, str]] = None
    options: Optional[Dict[str, Any]] = None


class ValidationResult(BaseModel):
    syntax_ok: bool
    errors: List[str] = []
    warnings: List[str] = []


class GenerateResponse(BaseModel):
    dag_code: str
    metadata: Optional[Dict[str, Any]] = None
    validation: ValidationResult


class ValidateRequest(BaseModel):
    dag_code: str


class ValidateResponse(ValidationResult):
    pass
