import pytest
from src.domain.transaction import Transaction, TransactionType
from src.infrastructure.repositories.json_transaction_repository import JsonTransactionRepository
from src.application.exceptions.custom_exceptions import DuplicateTransactionError, TransactionNotFoundError
from decimal import Decimal
from datetime import datetime


def test_transaction_to_dict():
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))

    assert JsonTransactionRepository.transaction_to_dict(transaction)[
        'id'] == transaction.id
    assert JsonTransactionRepository.transaction_to_dict(transaction)[
        'tr_type'] == 'expense'
    assert isinstance(JsonTransactionRepository.transaction_to_dict(
        transaction)['amount'], str)
    assert JsonTransactionRepository.transaction_to_dict(
        transaction)['category'] == transaction.category
    assert JsonTransactionRepository.transaction_to_dict(
        transaction)['description'] == transaction.description
    assert isinstance(JsonTransactionRepository.transaction_to_dict(
        transaction)['date'], str)


def test_dict_to_transaction():
    dictdata = {
        "id": 2,
        "tr_type": 'income',
        "amount": "500.26",
        "category": 'food',
        "description": 'daily food',
        "date": '2023-06-09T00:00:00'
    }
    assert JsonTransactionRepository.dict_to_transaction(dictdata).id == 2
    assert JsonTransactionRepository.dict_to_transaction(
        dictdata).tr_type == TransactionType.INCOME
    assert JsonTransactionRepository.dict_to_transaction(
        dictdata).amount == Decimal("500.26")
    assert JsonTransactionRepository.dict_to_transaction(
        dictdata).category == dictdata['category']
    assert JsonTransactionRepository.dict_to_transaction(
        dictdata).description == dictdata['description']
    assert isinstance(JsonTransactionRepository.dict_to_transaction(
        dictdata).date, datetime)


def test_go_back():
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    datadict = JsonTransactionRepository.transaction_to_dict(transaction)
    transaction1 = JsonTransactionRepository.dict_to_transaction(datadict)
    assert transaction1.id == transaction.id
    assert transaction1.tr_type == transaction.tr_type
    assert transaction1.amount == transaction.amount
    assert transaction1.category == transaction.category
    assert transaction1.description == transaction.description
    assert transaction1.date == transaction.date


def test_load(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    data = repo._load()
    assert data == []


def test_load_save(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    dictdata = {
        "id": 2,
        "tr_type": 'income',
        "amount": "500.26",
        "category": 'food',
        "description": 'daily food',
        "date": '2023-06-09T00:00:00'
    }
    repo._save([dictdata])
    data = repo._load()
    assert data == [dictdata]


def test_add(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    repo.add(transaction)
    assert repo._load()[0] == repo.transaction_to_dict(transaction)


def test_add_to_existing_data(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction1 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction2 = Transaction(3, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    repo.add(transaction)
    repo.add(transaction1)
    repo.add(transaction2)
    assert repo._load()[2] == repo.transaction_to_dict(transaction2)


def test_add_duplicate_id(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction1 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction2 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    repo.add(transaction)
    repo.add(transaction1)
    with pytest.raises(DuplicateTransactionError):
        repo.add(transaction2)
    assert repo._load()[0] == repo.transaction_to_dict(transaction)
    assert repo._load()[1] == repo.transaction_to_dict(transaction1)


def test_get(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction1 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction2 = Transaction(3, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    repo.add(transaction)
    repo.add(transaction1)
    repo.add(transaction2)
    ans1 = repo.get(1)
    assert ans1.id == transaction.id
    assert ans1.tr_type == transaction.tr_type
    assert ans1.amount == transaction.amount
    assert ans1.category == transaction.category
    assert ans1.description == transaction.description
    assert ans1.date == transaction.date
    assert repo.get(2).id == transaction1.id
    assert repo.get(3).id == transaction2.id
    with pytest.raises(TransactionNotFoundError):
        repo.get(4)

    with pytest.raises(ValueError):
        repo.get("dcksvji")


def test_get_all(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    assert repo.get_all() == []
    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction1 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction2 = Transaction(3, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    assert repo.get_all() == []
    repo.add(transaction)
    repo.add(transaction1)
    repo.add(transaction2)
    anslist = repo.get_all()
    assert anslist[0].id == transaction.id
    assert anslist[0].tr_type == transaction.tr_type
    assert anslist[0].amount == transaction.amount
    assert anslist[0].category == transaction.category
    assert anslist[0].description == transaction.description
    assert anslist[0].date == transaction.date
    assert anslist[1].id == transaction1.id
    assert anslist[1].tr_type == transaction1.tr_type
    assert anslist[1].amount == transaction1.amount
    assert anslist[1].category == transaction1.category
    assert anslist[1].description == transaction1.description
    assert anslist[1].date == transaction1.date
    assert anslist[2].id == transaction2.id
    assert anslist[2].tr_type == transaction2.tr_type
    assert anslist[2].amount == transaction2.amount
    assert anslist[2].category == transaction2.category
    assert anslist[2].description == transaction2.description
    assert anslist[2].date == transaction2.date


def test_delete(tmp_path):
    path = tmp_path / "test.json"
    repo = JsonTransactionRepository(path)
    with pytest.raises(ValueError):
        repo.delete(-1)
    with pytest.raises(ValueError):
        repo.delete(0)

    transaction = Transaction(1, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction1 = Transaction(2, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    transaction2 = Transaction(3, TransactionType.EXPENSE, Decimal(
        1000), "Salary", "Monthly salary", datetime(2023, 6, 1))
    repo.add(transaction)
    repo.add(transaction1)
    repo.add(transaction2)
    repo.delete(2)
    anslist = repo.get_all()
    assert anslist[0].id == transaction.id
    assert anslist[1].id == transaction2.id
    with pytest.raises(ValueError):
        repo.delete(4)

    with pytest.raises(ValueError):
        repo.delete("dcksvji")
