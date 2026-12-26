# Expense Tracker Dashboard

A Python and Streamlit application for recording expenses, reviewing transaction history, and analysing spending patterns with charts.

## Features

- Add and delete expense records.
- View and filter expenses by category, date, and amount.
- Download filtered expense data as a CSV file.
- Track a monthly budget and review budget alerts.
- Explore category-wise, daily, weekly, and monthly spending analytics.
- Generate expense forecasts, spending clusters, and anomaly-detection insights when sufficient data is available.
- Store records locally in SQLite.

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
└── supporting scripts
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
   .\.venv\Scripts\Activate.ps1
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

## Supporting scripts

The repository includes small scripts for inserting a sample expense, inspecting analysis output, displaying charts, and checking the SQLite connection. These are manual utility scripts rather than a configured automated test suite.

## Data and privacy

Expense records are stored in a local SQLite file named `expenses.db`. Do not commit this database or add real personal or financial records to the repository. Each user should create their own local database by running the application.
