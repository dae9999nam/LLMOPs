# Course #3 Advanced Data Engineering with Apache Airflow

[![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-3.1.7-017CEE?style=for-the-badge&logo=Apache%20Airflow&logoColor=white)](https://airflow.apache.org/)
[![Python](https://img.shields.io/badge/Python-3.12.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

- Python 3.12.12 installed on your system
- pip (Python package installer)
- Sufficient disk space (at least 4GB recommended)

## 🚀 Installation Steps

### 1. Verify Python Version

```bash
python --version
# Should output: Python 3.12.12
```

### 2. Create Virtual Environment

```bash
# Navigate to the project directory
cd /Users/shyun/Desktop/백승현/HKU/Extra\ curricular/Coursera/LLMOps/3.Advanced_data_engineering

# Create a virtual environment named 'venv'
python -m venv .venv
```

### 3. Activate Virtual Environment

```bash
# Activate the virtual environment
source .venv/bin/activate

# Your terminal prompt should now show (venv)
```

### 4. Install Apache Airflow 3.1.7

Refer to `constraints.sh`

```bash
source constraints.sh

# Install Apache Airflow with constraints
pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"
```
