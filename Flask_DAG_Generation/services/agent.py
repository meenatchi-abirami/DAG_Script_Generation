import os
import asyncio


class FlaskMockAgent:
    async def generate_dag(self, req):
        # req may be dict or pydantic model; accept both
        description = req.get('description') if isinstance(req, dict) else getattr(req, 'description', '')
        dag_id = None
        if isinstance(req, dict):
            dag_id = req.get('options', {}).get('dag_id')
        dag_id = dag_id or 'flask_autogen_dag'
        code = f"""from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def task():
    print('hello from flask agent')

with DAG('{dag_id}', start_date=datetime(2025,1,1), schedule_interval='@daily') as dag:
    t = PythonOperator(task_id='task', python_callable=task)
"""
        metadata = {'dag_id': dag_id}
        return code, metadata


_agent = None


def get_agent():
    global _agent
    if _agent is None:
        _agent = FlaskMockAgent()
    return _agent
