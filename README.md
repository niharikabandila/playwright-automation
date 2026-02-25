# Playwright Automation Framework

A professional Playwright framework for web automation testing using Python.

## Features

- Page Object Model (POM) implementation
- Fixtures for browser management
- Logging utilities
- Test data management (JSON, CSV, Excel)
- HTML reports
- Parallel test execution support

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install Playwright browsers:
   ```bash
   playwright install
   ```

3. Activate virtual environment (if not already):
   ```bash
   venv\Scripts\activate  # On Windows
   ```

## Running Tests

- Run all tests:
  ```bash
  pytest
  ```

- Run specific test:
  ```bash
  pytest tests/test_demo.py::test_example
  ```

- Run with HTML report:
  ```bash
  pytest --html=reports/report.html
  ```

- Run in parallel:
  ```bash
  pytest -n 4
  ```

## Project Structure

```
playwright-automation/
├── config/
│   └── playwright_config.py
├── pages/
│   └── base_page.py
├── tests/
│   └── test_demo.py
├── utils/
│   ├── logger.py
│   └── data_reader.py
├── test_data/
│   └── test_data.json
├── reports/
├── logs/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Adding New Tests

1. Create page objects in `pages/` extending `BasePage`
2. Add test data in `test_data/`
3. Write tests in `tests/` using fixtures from `conftest.py`