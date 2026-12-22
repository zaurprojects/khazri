FROM apache/airflow:3.4.1
COPY requirements.txt /tmp/requirements.txt
RUN python -m venv /home/airflow/khazri-venv \
    && PIP_USER=false /home/airflow/khazri-venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt