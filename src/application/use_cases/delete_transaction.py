from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository
import logging

logger = logging.getLogger(__name__)


class DeleteTransaction:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, transaction_id):
        self.repository.delete(transaction_id)
        logger.info(f"Transaction deleted successfully id={transaction_id}")
