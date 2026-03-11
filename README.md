# Enterprise API Automation Framework (Python)

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/Pytest-Testing-green)
![API Testing](https://img.shields.io/badge/API-Automation-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![CI](https://github.com/abubakarsaadat1194/enterprise-api-automation-framework/actions/workflows/api-tests.yml/badge.svg)
A professional API automation framework built using **Python, Pytest, and Requests**.  
This project demonstrates **clean test automation architecture**, API contract validation, logging, dynamic test data, and HTML reporting.

The framework is designed using a **layered architecture** similar to what is used by SDET teams in modern software companies.

---

# Project Overview

This framework automates API testing for the **Restful Booker API**, a public REST service used for practicing API automation.

The goal of this project is to demonstrate how to build a **scalable and maintainable API testing framework** using Python.

---

# Technologies Used

- Python 3
- Pytest
- Requests
- Pydantic
- Faker
- Pytest HTML Reports
- Logging

---

# Framework Architecture

The project follows a **layered architecture** to keep the code clean and maintainable.

```
enterprise-api-automation-framework
│
├── clients
│   └── booking_client.py
│
├── services
│   └── booking_service.py
│
├── models
│   └── booking_model.py
│
├── utils
│   ├── config.py
│   └── logger.py
│
├── tests
│   ├── test_auth_token.py
│   ├── test_create_booking.py
│   ├── test_get_booking.py
│   ├── test_update_booking.py
│   └── test_delete_booking.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Architecture Explanation

### Clients Layer
Handles all **raw HTTP communication** with the API.

### Services Layer
Contains the **business logic** for API interactions.

### Models Layer
Defines **API response validation models** using Pydantic.

### Utils Layer
Contains reusable utilities such as:
- configuration
- logging

### Tests Layer
Contains all **pytest test cases**.

### Fixtures
`conftest.py` provides reusable fixtures such as:
- authentication tokens
- dynamic test data

---

# Test Coverage

This framework tests the following API operations:

| Test Case | Description |
|------|------|
| test_auth_token | Verify authentication token generation |
| test_create_booking | Create a new booking |
| test_get_booking | Retrieve booking details |
| test_update_booking | Update booking information |
| test_delete_booking | Delete an existing booking |

---

# Key Features

### Layered Test Architecture
Separates HTTP communication, business logic, and test validation.

### API Contract Validation
Uses **Pydantic models** to ensure API responses match expected schemas.

### Dynamic Test Data
Uses **Faker** to generate random user data for every test execution.

### Logging System
Logs all API requests and responses for easier debugging.

### HTML Test Reports
Generates a detailed HTML report after test execution.

### Test Markers
Supports test grouping using pytest markers such as:

```python
@pytest.mark.smoke
@pytest.mark.regression
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/enterprise-api-automation-framework.git
```

Navigate into the project directory:

```bash
cd enterprise-api-automation-framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running Tests

Run the full test suite:

```bash
pytest -v -s
```

Generate HTML report:

```bash
pytest --html=report.html
```

Run only smoke tests:

```bash
pytest -m smoke
```

---

# Example Test Output

```
REQUEST → POST /auth
STATUS → 200

REQUEST → POST /booking
STATUS → 200

REQUEST → GET /booking/1010
STATUS → 200
```

---

# Learning Goals

This project demonstrates:

- API automation framework design
- layered architecture for test automation
- contract validation using Pydantic
- reusable pytest fixtures
- dynamic test data generation
- logging and reporting

---

# Author

Abu Bakar Saadat

Software Quality Assurance | Test Automation | Python | API Testing