# Expense Tracker

A simple command-line expense tracker built with Python.

> **This is primarily a learning project.**
> The main goal was to practice software architecture, testing, clean code, and common software engineering techniques through a small and manageable project.

## Learning Goals

The main purpose of this project was to learn and practice:

- **Layered Architecture** — separating Domain, Application, Infrastructure, and Presentation responsibilities.
- **Repository Pattern** — separating application logic from data storage.
- **Dependency Injection** — passing repository implementations into use cases.
- **Abstraction** — defining `TransactionRepository` instead of coupling the application to JSON storage.
- **Fake Repository** — testing application logic without depending on the real database/storage layer.
- **Custom Exceptions** — creating meaningful application-specific errors.
- **Unit Testing** — writing tests with `pytest`.
- **Logging** — recording application events and errors.
- **Configuration** — managing settings with environment variables and `.env`.
- **Refactoring** — improving the structure of existing code without changing its behavior.
- **Code Coverage** — measuring which parts of the application are covered by tests.

The project was intentionally kept small so that these concepts could be learned and applied without the complexity of a large production system.

## Features

- Add income and expense transactions
- Get a transaction by ID
- List all transactions
- Delete transactions
- JSON-based persistence
- Input validation
- Custom exceptions
- Logging
- Environment-based configuration

## Architecture

The project uses a layered architecture inspired by Clean Architecture principles.

```text
expense-tracker/
│
├── data/
│   └── db.example.json
│
├── src/
│   ├── domain/
│   │   └── transaction.py
│   │
│   ├── application/
│   │   ├── exceptions/
│   │   ├── repositories/
│   │   └── use_cases/
│   │
│   ├── infrastructure/
│   │   └── repositories/
│   │
│   ├── presentation/
│   │   └── cli.py
│   │
│   └── config/
│
├── tests/
├── .env.example
├── main.py
└── requirements.txt
```

### Domain

Contains the core `Transaction` entity and its validation rules.

### Application

Contains the application use cases:

```text
CreateTransaction
GetTransaction
GetAllTransactions
DeleteTransaction
```

It also defines the `TransactionRepository` abstraction.

The application layer does not depend directly on JSON storage.

### Infrastructure

Contains implementations of external concerns.

Currently, `JsonTransactionRepository` provides JSON-based persistence.

Because the application depends on the repository abstraction, the storage implementation can later be replaced with something such as PostgreSQL without changing the use cases.

### Presentation

Contains the CLI and is responsible for interacting with the user.

### Config

Contains application configuration such as database paths and logging settings.

## Repository & Testing

The repository abstraction makes the application easier to test.

For application-layer tests, a `FakeTransactionRepository` is used instead of the real JSON repository:

```text
Application Use Case
        │
        ▼
TransactionRepository
        │
        ▼
FakeTransactionRepository
```

This allows the application logic to be tested independently from the infrastructure layer.

## CLI

The application provides a simple interactive command-line interface:

```text
================================
        Expense Tracker
================================

1. Add transaction
2. Get transaction
3. Get all transactions
4. Delete transaction
5. Exit
```

Transactions contain:

- ID
- Type
- Amount
- Category
- Description
- Date

## Testing

Tests are written with `pytest`.

```bash
python -m pytest
```

Current result:

```text
28 passed
```

Coverage can be checked with:

```bash
python -m pytest --cov=src
```

## Installation & Usage

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` based on `.env.example`, then run:

```bash
python main.py
```

## Technologies

- Python
- pytest
- pytest-cov
- python-dotenv
- JSON
- Python Logging

## Future Improvements

Possible future improvements include:

- Replace JSON storage with PostgreSQL
- Add CLI tests
- Add transaction editing
- Add filtering and reporting
- Add a web interface

---

[🇮🇷 فارسی](README.fa.md)
