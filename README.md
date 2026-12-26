# Expense Tracker Dashboard

A Python and Streamlit application for recording expenses, reviewing transaction history, and analysing spending patterns with charts.

## Features

- Add and delete expense records.
- View and filter expenses.
- Export expense data as CSV (where enabled in the app).
- Track a monthly budget.
- Review category-wise and time-based spending analytics.
- Store records locally in an SQLite database.

## Tech stack

- Python
- Streamlit
- SQLite
- Pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn

## Project structure

```text
expense-tracker/
├── app.py
├── database.py
├── analysis.py
├── charts.py
├── ml_models.py
├── requirements.txt
├── README.md
├── *_test.py
└── docs/
    └── project-report.docx
```

## Setup and run

Use Python 3.10 or later.

1. Clone the repository and move into the project directory:

   ```bash
   git clone https://github.com/Prakhyat2005/expense-tracker.git
   cd expense-tracker
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\\.venv\\Scripts\\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

The application creates `expenses.db` locally when the database module initializes. The database is intentionally excluded from version control so personal expense records are not published.

## Tests

The repository includes test scripts. Run them with the project's test runner after installing the dependencies, for example:

```bash
python -m pytest
```

## Data and privacy

Expense records are stored in a local SQLite file named `expenses.db`. Do not commit this database or add real personal/financial records to the repository. Each user should create their own local database by running the application.

## Project report

The accompanying project report is available in [`docs/project-report.docx`](docs/project-report.docx).
