from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository


class GetAllTransactions:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self):
        transactions = self.repository.get_all()
        return transactions
