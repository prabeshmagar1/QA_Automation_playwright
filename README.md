# Playwright Python Automation Framework

## Overview

This project is a QA Automation Framework developed using **Playwright**, **Pytest**, and **Python** for end-to-end web application testing.

The framework is designed with reusable utilities, logging, reporting, and scalable test architecture to support automated functional testing for modern web applications.

---

# Features

* End-to-End UI Automation Testing
* Cross Browser Testing
* Pytest Framework Integration
* Logging Support
* HTML Test Reports
* Screenshot Capture on Failure
* Reusable Utility Functions
* Scalable Test Structure
* Clean and Maintainable Code
* Automated Test Execution

---

# Tech Stack

* Python
* Playwright
* Pytest
* Pytest-HTML
* Logging
* Git & GitHub

---

# Project Structure

```bash
QA_Automation_playwright/
│
├── tests/
│   ├── test_login.py
│   ├── test_static_table.py
│   └── test_dashboard.py
│
├── utils/
│   ├── logger.py
│   └── helpers.py
│
├── logs/
│
├── screenshots/
│
├── reports/
│
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

## Navigate to Project Folder

```bash
cd QA_Automation_playwright
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

---

# Run Tests

Run all tests:

```bash
pytest -s -v
```

Run specific test:

```bash
pytest tests/test_static_table.py -s -v
```

Run in headed mode:

```bash
pytest -s -v --headed
```

---

# Generate HTML Report

```bash
pytest --html=reports/report.html
```

---

# Logging

The framework supports logging for better debugging and execution tracking.

Example log format:

```text
2026-05-07 20:15:22 - INFO - Test execution started
2026-05-07 20:15:30 - INFO - Login successful
```

---

# Screenshot Handling

Screenshots can be captured automatically during test failures for easier debugging.

---

# Test Scenarios Covered

* Login Validation
* Static Table Validation
* Dashboard Verification
* Playwright locators
* playwright css locators
* playwright xpath locators
* UI Element Validation
* Form Handling
* dropdown handling 
* Navigation Testing

---

# Best Practices Implemented

* Reusable functions
* Structured project hierarchy
* Clean logging implementation
* Maintainable automation framework
* Scalable test architecture
* Separation of test logic and utilities

---

# Future Improvements

* Page Object Model (POM)
* API Testing Integration
* CI/CD Integration
* GitHub Actions
* Docker Support
* Parallel Test Execution
* Allure Reporting

---

# Author

Prabesh Thapa Magar

QA Automation Engineer | Playwright | Pytest | Python

---

# GitHub

Feel free to explore, fork, and contribute to this project.

---
