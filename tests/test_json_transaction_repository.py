import pytest
from src.domain.transaction import Transaction, TransactionType
from src.infrastructure.repositories.json_transaction_repository import JsonTransactionRepository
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


def test_load():
    repo = JsonTransactionRepository()
    data = repo._load('temp/test.json')
    assert data == []


def test_load_save():
    repo = JsonTransactionRepository()
    dictdata = {
        "id": 2,
        "tr_type": 'income',
        "amount": "500.26",
        "category": 'food',
        "description": 'daily food',
        "date": '2023-06-09T00:00:00'
    }
    repo._save([dictdata], 'temp/test.json')
    data = repo._load('temp/test.json')
    assert data == [dictdata]
