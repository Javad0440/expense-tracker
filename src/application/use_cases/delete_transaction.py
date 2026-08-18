from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository


class DeleteTransaction:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, trtransaction_id):
        self.repository.delete(trtransaction_id)
