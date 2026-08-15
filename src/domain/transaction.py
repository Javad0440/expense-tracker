from decimal import Decimal
from datetime import datetime
from enum import Enum


class TransactionType(Enum):
    INCOME = 'income'
    EXPENSE = 'expense'


class Transaction():
    def __init__(self, id, tr_type, amount, category, description, date):

        if isinstance(id, int) and id > 0:
            self.id = id
        else:
            raise ValueError("ID must be a positive integer.")

        if isinstance(tr_type, TransactionType):
            self.tr_type = tr_type
        else:
            raise ValueError("Transaction type is invalid.")

        if isinstance(amount, Decimal) and amount > 0:
            self.amount = amount
        else:
            raise ValueError("Amount must be a positive decimal.")

        if isinstance(category, str) and category.strip() != "":
            self.category = category.strip()
        else:
            raise ValueError("Category must be a non-empty string.")

        if description is None or isinstance(description, str):
            self.description = description
        else:
            raise ValueError("Description must be a string.")

        if isinstance(date, datetime):
            self.date = date
        else:
            raise ValueError("Date must be a datetime object.")
