from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def examples():
    return [
        {
            "title": "Simple linear DAG",
            "description": "Two tasks in sequence: extract -> load",
            "generated_dag_code": """
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def task1():
    print('extract')

def task2():
    print('load')

with DAG('simple_linear', start_date=datetime(2025,1,1), schedule_interval='@daily') as dag:
    t1 = PythonOperator(task_id='extract', python_callable=task1)
    t2 = PythonOperator(task_id='load', python_callable=task2)
    t1 >> t2
""",
        }
    ]
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def examples():
    return [
        {
            "title": "Simple linear DAG",
            "description": "Two tasks in sequence: extract -> load",
            "generated_dag_code": """
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def task1():
    print('extract')

def task2():
    print('load')

with DAG('simple_linear', start_date=datetime(2025,1,1), schedule_interval='@daily') as dag:
    t1 = PythonOperator(task_id='extract', python_callable=task1)
    t2 = PythonOperator(task_id='load', python_callable=task2)
    t1 >> t2
""",
        }
    ]
