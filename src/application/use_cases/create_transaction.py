from src.domain.transaction import Transaction
from src.application.repositories.transaction_repository import TransactionRepository
import logging

logger = logging.getLogger(__name__)


class CreateTransaction:
    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    def execute(self, id, tr_type, amount, category, description, date):
        transaction = Transaction(
            id, tr_type, amount, category, description, date)
        self.repository.add(transaction)
        logger.info(f"Transaction created successfully id={transaction.id}")
        return transaction
