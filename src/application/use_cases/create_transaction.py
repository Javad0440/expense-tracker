from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository


class CreateTransaction:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, id, tr_type, amount, category, description, date):
        transaction = Transaction(
            id, tr_type, amount, category, description, date)
        self.repository.add(transaction)
        return transaction
