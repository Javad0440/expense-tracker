import pytest
from src.domain.transaction import Transaction, TransactionType
from decimal import Decimal
from datetime import datetime


def test_transaction():
    transaction = Transaction(1, TransactionType.INCOME, Decimal(
        "1000"), "Salary", "Monthly salary", datetime(2023, 6, 1))
    assert transaction.id == 1
    assert transaction.tr_type == TransactionType.INCOME
    assert transaction.amount == Decimal("1000")
    assert transaction.category == "Salary"
    assert transaction.description == "Monthly salary"
    assert transaction.date == datetime(2023, 6, 1)


def test_transaction_invalid_id():
    with pytest.raises(ValueError):
        Transaction(-1, TransactionType.INCOME, Decimal("1000"),
                    "Salary", "Monthly salary", datetime(2023, 6, 1))
    with pytest.raises(ValueError):
        Transaction(0, TransactionType.INCOME, Decimal("1000"),
                    "Salary", "Monthly salary", datetime(2023, 6, 1))
    with pytest.raises(ValueError):
        Transaction('dcjdk', TransactionType.INCOME, Decimal("1000"),
                    "Salary", "Monthly salary", datetime(2023, 6, 1))


def test_transaction_TransactionType():
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    assert transaction.tr_type == TransactionType.EXPENSE
    with pytest.raises(ValueError):
        Transaction(1, 'income', Decimal("1000"), "Salary",
                    "Monthly salary", datetime(2023, 6, 1))


def test_amount():
    with pytest.raises(ValueError):
        Transaction(1, TransactionType.INCOME, Decimal("-1000"),
                    "Salary", "Monthly salary", datetime(2023, 6, 1))
    with pytest.raises(ValueError):
        Transaction(1, TransactionType.INCOME, 4.00254, "Salary",
                    "Monthly salary", datetime(2023, 6, 1))


def test_category():
    with pytest.raises(ValueError):
        Transaction(1, TransactionType.INCOME, Decimal("1000"),
                    "", "Monthly salary", datetime(2023, 6, 1))
    with pytest.raises(ValueError):
        Transaction(1, TransactionType.INCOME, Decimal("1000"),
                    "     ", "Monthly salary", datetime(2023, 6, 1))


def test_description():
    with pytest.raises(ValueError):
        Transaction(1, TransactionType.INCOME, Decimal("1000"),
                    "Salary", 1565, datetime(2023, 6, 1))
    transaction = Transaction(1, TransactionType.INCOME, Decimal(
        "1000"), 'salary', None, datetime(2023, 6, 1))
    assert transaction.description is None


def test_time():
    transaction = Transaction(1, TransactionType.INCOME, Decimal(
        "1000"), "Salary", "Monthly salary", datetime(2023, 6, 1))
    assert transaction.date == datetime(2023, 6, 1)

    with pytest.raises(ValueError):
        Transaction(
            1,
            TransactionType.INCOME,
            Decimal("1000"),
            "Salary",
            "Monthly salary",
            '2023, 6, 1'
        )
