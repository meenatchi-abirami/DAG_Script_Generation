from typing import Tuple, Dict, Any
import os
import asyncio
from ..models.schemas import GenerateRequest
from ..services.validator import validate_code


class OpenAIAgent:
    def __init__(self, api_key: str = None):
        # Do not import openai at module import time to avoid hard dependency during static checks
        self._api_key = api_key or os.getenv("OPENAI_API_KEY")

    async def generate_dag(self, req: GenerateRequest) -> Tuple[str, Dict[str, Any]]:
        # Lazy import to keep module import safe when openai isn't installed
        try:
            from dotenv import load_dotenv
        except Exception:
            load_dotenv = None

        if load_dotenv is not None:
            try:
                load_dotenv()
            except Exception:
                pass

        try:
            import openai
        except Exception as e:
            raise RuntimeError(
                "openai package is required for the real agent. Install with `pip install openai python-dotenv`"
            ) from e

        if self._api_key:
            openai.api_key = self._api_key
        else:
            # Expect environment variable OPENAI_API_KEY to be set
            if not openai.api_key and not os.getenv("OPENAI_API_KEY"):
                raise RuntimeError("OPENAI_API_KEY not set in environment or agent not initialized with api_key")

        model = None
        if req.options and isinstance(req.options, dict):
            model = req.options.get("model")
        model = model or "gpt-4o"

        # System message to constrain outputs to Python DAG code only
        system_message = (
            "You are an expert data engineer specializing in Apache Airflow.\n"
            "Generate a valid and runnable Airflow DAG in Python based on the user input.\n"
            "Include proper imports, default_args, DAG definition, tasks (PythonOperator or @task), and dependencies.\n"
            "Do NOT execute commands. Output ONLY the Python code for the DAG file (no explanation)."
        )

        # Create a user message from the description (simple conversion)
        def convert_input_to_paragraph(input_str: str) -> str:
            if not input_str:
                return "Generate a simple two-task DAG that prints hello world."
            input_list = input_str.split(",")
            formatted_input = " ".join([task.strip() for task in input_list if task.strip()])
            return f"Generate an Airflow DAG that {formatted_input}."

        user_msg = convert_input_to_paragraph(req.description)

        messages = [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_msg},
        ]

        temperature = 0.0
        if req.options and isinstance(req.options, dict):
            try:
                temperature = float(req.options.get("temperature", 0.0))
            except Exception:
                temperature = 0.0

        # Call OpenAI in a thread to avoid blocking the event loop if the client is synchronous
        def call_openai():
            # Use ChatCompletion API
            resp = openai.ChatCompletion.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=1500,
            )
            return resp

        try:
            resp = await asyncio.to_thread(call_openai)
        except Exception as e:
            raise RuntimeError(f"OpenAI request failed: {e}") from e

        # extract text
        try:
            content = resp["choices"][0]["message"]["content"]
        except Exception:
            # Fallback for older API shapes
            content = resp["choices"][0]["text"]

        # Simple metadata
        dag_id = None
        if req.options and isinstance(req.options, dict):
            dag_id = req.options.get("dag_id")
        dag_id = dag_id or "autogen_dag"

        metadata = {"dag_id": dag_id}

        return content, metadata

    async def validate_code(self, code: str):
        return validate_code(code)


_agent = None


def get_agent(api_key: str = None):
    global _agent
    if _agent is None:
        _agent = OpenAIAgent(api_key=api_key)
    return _agent

