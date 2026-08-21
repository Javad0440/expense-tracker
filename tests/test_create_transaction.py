from tests.fake_transaction_repository import FakeTransactionRepository
from src.application.use_cases.create_transaction import CreateTransaction
from src.application.use_cases.get_transaction import GetTransaction
from src.domain.transaction import TransactionType
import pytest
from datetime import datetime
from decimal import Decimal


def test_fake_create_transaction():
    fake_repo = FakeTransactionRepository()
    create = CreateTransaction(fake_repo)
    get = GetTransaction(fake_repo)
    create.execute(1, TransactionType.EXPENSE, Decimal(1000),
                   "Salary", "Monthly salary", datetime(2023, 6, 1))
    get_transaction = get.execute(1)
    assert len(fake_repo.get_all()) == 1
    assert fake_repo.get(1) == get_transaction

    with pytest.raises(ValueError):
        create.execute(1, TransactionType.EXPENSE, Decimal(1000),
                       "Salary", "Monthly salary", datetime(2023, 6, 1))

    create.execute(2, TransactionType.INCOME, Decimal(2000),
                   "Freelance", "Project payment", datetime(2023, 6, 2))

    get_transaction_2 = get.execute(2)
    assert get_transaction_2.id == 2
    assert get_transaction_2.tr_type == TransactionType.INCOME
    assert get_transaction_2.amount == Decimal(2000)
    assert get_transaction_2.category == "Freelance"
    assert get_transaction_2.description == "Project payment"
    assert get_transaction_2.date == datetime(2023, 6, 2)
