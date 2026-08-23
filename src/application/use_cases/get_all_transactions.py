from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository
import logging

logger = logging.getLogger(__name__)


class GetAllTransactions:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self):
        transactions = self.repository.get_all()
        logger.info("Retrieved all transactions successfully")
        return transactions
