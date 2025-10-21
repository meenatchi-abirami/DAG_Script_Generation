import streamlit as st
import requests

# Sidebar - backend URL (unique key)
BACKEND = st.sidebar.text_input('Backend URL', value='http://localhost:8000', key='backend_url')

st.title('DAG Generation Chatbot (clean)')

# Main inputs with unique keys
description = st.text_area('Describe your pipeline', height=150, key='description_clean')
dag_id = st.text_input('DAG ID (optional)', key='dag_id_clean')
temperature = st.slider('Model temperature', min_value=0.0, max_value=1.0, value=0.0, step=0.01, key='temperature_clean')

if st.button('Generate DAG', key='generate_btn_clean'):
    payload = {
        "description": description,
        "options": {"dag_id": dag_id or None, "temperature": float(temperature)}
    }

    try:
        resp = requests.post(f"{BACKEND}/generate/", json=payload, timeout=60)
        resp.raise_for_status()
        data = resp.json()

        st.subheader('Generated DAG')
        st.code(data.get('dag_code', ''), language='python')

        st.subheader('Validation')
        st.json(data.get('validation', {}))

        # Download button
        dag_code = data.get('dag_code', '')
        if dag_code:
            filename = (dag_id or 'generated_dag') + '.py'
            st.download_button('Download DAG', dag_code, file_name=filename, mime='text/x-python', key='download_btn_clean')

    except Exception as e:
        st.error(f'Error: {e}')
