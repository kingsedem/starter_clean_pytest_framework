# Python Pytest API Testing Framework

A modular API testing framework for a User Management REST API. Built with Python, pytest, and requests, following separation of concerns to keep HTTP logic, test data, and assertions cleanly separated.

## Features

- **CRUD Coverage**: Create, Read, Update (full & partial), and Delete user operations
- **Authentication Flow**: Login and access token retrieval
- **Modular Architecture**: Separated clients, models, and test layers
- **Custom Marks**: Tests categorized as `regression_test`, `sanity_test`, or `smoke_test`
- **Reusable Fixtures**: Shared user creation, login, and token fixtures via conftest
- **Environment Configurable**: BASE_URL configurable via environment variable

## Tech Stack

- **Language**: Python 3.12
- **Test Framework**: pytest 9.0.2
- **HTTP Client**: requests 2.33.1
- **Test Data**: Faker 40.12.0

## Project Structure

```
CleanPytestFramework/
├── config/
│   ├── __init__.py
│   └── settings.py              # Environment-based configuration
├── clients/
│   ├── __init__.py
│   ├── base_client.py           # Base HTTP client (session, headers, methods)
│   └── user_client.py           # User API endpoints
├── models/
│   ├── __init__.py
│   └── user.py                  # Payload builders for user operations
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Session-scoped client fixture
│   └── user_management/
│       ├── __init__.py
│       ├── conftest.py          # User-specific fixtures (created_user, access_token)
│       └── test_crud_user.py    # User CRUD test cases
├── pytest.ini                   # Pytest config and custom mark registration
├── requirements.txt
└── README.md
```

### Layer Responsibilities

| Layer | Directory | Responsibility |
|-------|-----------|----------------|
| **Config** | `config/` | Environment settings (`BASE_URL`) |
| **Clients** | `clients/` | All HTTP logic (session, headers, requests) |
| **Models** | `models/` | Payload construction and fake data generation |
| **Tests** | `tests/` | Assertions and test flow only |

## Installation

### Prerequisites

- Python 3.12+

### Setup

```bash
# Clone the repository
git clone <repo-url>
cd python_pytest_framework_personal

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run All Tests

```bash
pytest -v
```

### Run by Custom Mark

```bash
pytest -m smoke_test -v
pytest -m sanity_test -v
pytest -m regression_test -v
```

### Override Base URL

```bash
export BASE_URL=https://staging.example.com
pytest -v
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `BASE_URL` | API base URL | `https://demo.ahmadwaqar.dev` |

## API Under Test

This framework tests a User Management CRUD API. API documentation is available at [https://demo.ahmadwaqar.dev/docs](https://demo.ahmadwaqar.dev/docs).

### Endpoints Covered

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/user/` | Create a new user |
| POST | `/api/v1/auth/login` | Login and get access token |
| GET | `/api/v1/user/{id}` | Get user by ID |
| PUT | `/api/v1/user/{id}` | Full update user |
| PATCH | `/api/v1/user/{id}` | Partial update user |
| DELETE | `/api/v1/user/{id}` | Delete user |

## Adding New API Modules

To add tests for a new API domain (e.g., products):

1. **Client**: Create `clients/product_client.py` extending `BaseClient`
2. **Model**: Create `models/product.py` with payload builders
3. **Tests**: Create `tests/product_management/conftest.py` and `test_*.py` files
