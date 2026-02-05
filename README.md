# Playwright + Pytest-BDD (No MCP) - SauceDemo

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Configure
Copy `.env.example` to `.env` and set your values.
run setx pour mettre varivable d env pour le mot de passe

## Run
```bash
pytest 
```

This project:
- Executes tests from `step_definitions/test_*.py`
- Keeps fixtures in `conftest.py`
- Uses XPath selectors in Page Objects
- Uses Playwright **directly** (no MCP helpers)
