from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository


class GetTransaction():
    def __init__(self, repository: TransactionRepository):
        self.reository = repository

    def execute(self, transaction_id):
        transaction = self.repository.get(transaction_id)
