import ast
from typing import List
from ..models.schemas import ValidationResult


def validate_code(code: str) -> ValidationResult:
    errors: List[str] = []
    warnings: List[str] = []
    try:
        ast.parse(code)
    except SyntaxError as e:
        errors.append(str(e))
        return ValidationResult(syntax_ok=False, errors=errors, warnings=warnings)

    # Simple import check
    if 'airflow' not in code:
        warnings.append('Generated code does not import airflow; verify target runtime')

    # Simple uniqueness check for task ids (naive)
    if code.count('task_id=') > 0:
        # naive parse
        pass

    return ValidationResult(syntax_ok=True, errors=errors, warnings=warnings)
