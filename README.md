# Secure Data Pipeline with Privacy

## Project overview
This student project guide demonstrates an ETL workflow that reads structured data, validates and cleans it, protects identifiers, stores protected records, and records operational events. It also introduces the privacy-versus-utility evaluation.

## Objectives
- Build an ETL pipeline for structured data.
- Clean records and handle missing values.
- Identify and protect personally identifiable information (PII).
- Demonstrate pseudonymization and generalization.
- Introduce differential privacy for selected aggregate outputs.
- Record audit events and demonstrate role-based permissions.
- Compare original and protected analytical results.

## Architecture
1. Dataset: synthetic customer CSV.
2. Extract: read input and validate required columns.
3. Transform: remove duplicates, validate numeric ranges and handle missing values.
4. Protect: create keyed pseudonyms and generalize age.
5. Load: store protected records in SQLite.
6. Audit: record timestamps, job IDs, events and outcomes.
7. Evaluate: compare original and protected outputs using MAE/RMSE.

## Project structure
```text
Secure-Data-Pipeline-Privacy/
├── dataset/
│   └── customers.csv
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── anonymize.py
│   ├── differential_privacy.py
│   ├── load.py
│   ├── audit.py
│   ├── access_control.py
│   ├── evaluation.py
│   └── pipeline.py
├── notebooks/
│   └── README.md
├── results/
│   └── README.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Technologies
Python, Pandas, NumPy, SQLite, Matplotlib, Streamlit, Pytest and Git.

## Setup
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Set a secret in the terminal before running. Do not put the secret in source code or commit it:
```powershell
$env:PSEUDONYM_SECRET = "replace-with-a-long-random-secret"
python src/pipeline.py
```

## Evaluation
Use `src/evaluation.py` to calculate MAE and RMSE for actual experiment outputs. Record the privacy mechanism, sensitivity, epsilon, clipping rules, repeated-run variability and processing time. Expected trends are hypotheses, not measured findings.

## Security and limitations
The sample data is synthetic. Keyed pseudonymization is not the same as anonymization; quasi-identifiers may still enable re-identification. The Laplace helper is an educational demonstration and does not include formal privacy-budget accounting or production safeguards. The access-control helper is also illustrative, not a complete authentication system. Use a vetted differential privacy library, server-side authorization, encryption, secret management and a reviewed threat model before any real deployment.

## Author
Thennarasu M.
