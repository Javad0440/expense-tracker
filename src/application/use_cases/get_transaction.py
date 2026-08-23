from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository
import logging

logger = logging.getLogger(__name__)


class GetTransaction():
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, transaction_id):
        transaction = self.repository.get(transaction_id)
        logger.info(f"Transaction retrieved successfully id={transaction.id}")
        return transaction
