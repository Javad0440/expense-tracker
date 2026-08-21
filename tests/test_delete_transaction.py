from src.application.use_cases.delete_transaction import DeleteTransaction
from tests.fake_transaction_repository import FakeTransactionRepository
from src.application.use_cases.create_transaction import CreateTransaction
from src.domain.transaction import TransactionType
import pytest
from datetime import datetime
from decimal import Decimal


def test_fake_delete_transaction():
    fake_repo = FakeTransactionRepository()
    create = CreateTransaction(fake_repo)
    delete = DeleteTransaction(fake_repo)
    create.execute(1, TransactionType.EXPENSE, Decimal(1000),
                   "Salary", "Monthly salary", datetime(2023, 6, 1))
    create.execute(2, TransactionType.INCOME, Decimal(2000),
                   "Freelance", "Project payment", datetime(2023, 6, 2))
    create.execute(3, TransactionType.EXPENSE, Decimal(3000),
                   "Salary", "Monthly salary", datetime(2023, 6, 3))

    assert len(fake_repo.get_all()) == 3

    deleted_transaction = delete.execute(2)
    # assert deleted_transaction == 2
    assert len(fake_repo.get_all()) == 2
