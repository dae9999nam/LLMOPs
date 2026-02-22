AIRFLOW_VERSION=3.1.7
PYTHON_VERSION="$(python --version | cut -d " " -f 2 | cut -d "." -f 1,2)"

CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"