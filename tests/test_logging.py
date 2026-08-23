from src.application.use_cases.create_transaction import CreateTransaction
from src.infrastructure.repositories.json_transaction_repository import JsonTransactionRepository
from src.domain.transaction import TransactionType
import logging
from decimal import Decimal
from datetime import datetime
import pytest


def test_create_transaction_log(tmp_path, caplog):
    # arrange
    path = tmp_path / "test_log.log"
    repo = JsonTransactionRepository(path)
    create_transaction = CreateTransaction(repo)

    # act
    with caplog.at_level(logging.INFO):
        create_transaction.execute(1, TransactionType.EXPENSE, Decimal(1000),
                                   "Salary", "Monthly salary", datetime(2023, 6, 1))

    # assert
    assert "Transaction created successfully id=1" in caplog.text


def test_transaction_already_exists_log(tmp_path, caplog):
    # arrange
    path = tmp_path / "test_log.log"
    repo = JsonTransactionRepository(path)
    create_transaction = CreateTransaction(repo)

    # act
    create_transaction.execute(
        1, TransactionType.EXPENSE, Decimal(1000), "Salary", "Monthly salary", datetime(2023, 6, 1))

    with caplog.at_level(logging.WARNING):
        with pytest.raises(ValueError):
            create_transaction.execute(
                1, TransactionType.EXPENSE, Decimal(1000), "Salary", "Monthly salary", datetime(2023, 6, 1))

    # assert
    assert "Transaction already exists id=1" in caplog.text
