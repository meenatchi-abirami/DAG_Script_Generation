from flask import request, jsonify
from . import api_bp
from services.agent import get_agent
from services.validator import validate_code


@api_bp.route('/healthz', methods=['GET'])
def healthz():
    return jsonify({'status': 'ok'})


@api_bp.route('/examples', methods=['GET'])
def examples():
    return jsonify([
        {
            'title': 'Simple linear DAG',
            'description': 'Two tasks in sequence',
            'generated_dag_code': 'from airflow import DAG\n...'
        }
    ])


@api_bp.route('/generate', methods=['POST'])
def generate():
    payload = request.get_json() or {}
    agent = get_agent()
    # agent.generate_dag may be async in original; run sync wrapper
    import asyncio
    dag_code, metadata = asyncio.run(agent.generate_dag(payload)) if hasattr(agent, 'generate_dag') else ("", {})
    validation = validate_code(dag_code)
    return jsonify({'dag_code': dag_code, 'metadata': metadata, 'validation': validation.dict() if hasattr(validation, 'dict') else validation})


@api_bp.route('/validate', methods=['POST'])
def validate():
    payload = request.get_json() or {}
    code = payload.get('dag_code', '')
    validation = validate_code(code)
    return jsonify(validation.dict() if hasattr(validation, 'dict') else validation)
