# GlobalPulse AI

An end-to-end analytics and machine-learning portfolio project for monitoring global economic, demographic, energy, and climate indicators.

## Project goals
- Build a reproducible data pipeline for country-year indicators.
- Analyze trends and compare countries/regions with SQL and Python.
- Train baseline ML models for indicator forecasting / risk classification.
- Publish an executive Power BI dashboard.
- Deploy the pipeline and model artifacts on AWS.

## Phase 1 — Foundation
This starter establishes the project scope, repository structure, environment, data contract, and first ingestion placeholder.

## Planned stack
- Python, pandas, NumPy, scikit-learn, Jupyter
- PostgreSQL / SQLite for local development; AWS RDS or S3 in deployment
- Power BI for reporting
- Git + GitHub for version control
- AWS S3, IAM, and optionally Lambda / ECS for deployment

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python src/ingestion/validate_environment.py
```

## Data contract (initial)
One observation represents one country, one year, and one indicator:
`country_code`, `country_name`, `year`, `indicator_code`, `indicator_name`, `value`, `unit`, `source`, `retrieved_at`.

Do not commit credentials, private data, or large raw datasets. Store raw files under `data/raw/` locally and configure Git LFS or cloud storage if needed.
