import ast
from typing import List


def validate_code(code: str):
    errors: List[str] = []
    warnings: List[str] = []
    try:
        ast.parse(code)
    except SyntaxError as e:
        errors.append(str(e))
        return {"syntax_ok": False, "errors": errors, "warnings": warnings}

    if 'airflow' not in code:
        warnings.append('Generated code does not import airflow; verify target runtime')

    return {"syntax_ok": True, "errors": errors, "warnings": warnings}
