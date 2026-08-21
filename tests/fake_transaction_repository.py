from src.application.repositories.transaction_repository import TransactionRepository


class FakeTransactionRepository(TransactionRepository):
    def __init__(self):
        self.transactions = []

    def add(self, transaction):
        existing_ids = [t.id for t in self.transactions]
        if transaction.id in existing_ids:
            raise ValueError('Transaction Already Exists')
        else:
            self.transactions.append(transaction)

    def get(self, transaction_id):
        if not isinstance(transaction_id, int):
            raise ValueError('transaction_id must be integer')
        else:
            for transaction in self.transactions:
                if transaction.id == transaction_id:
                    return transaction
            raise ValueError('this transaction id not exist')

    def get_all(self):
        return self.transactions

    def delete(self, transaction_id):
        if not isinstance(transaction_id, int) or transaction_id <= 0:
            raise ValueError('transaction_id must be a positive integer')
        for i, transaction in enumerate(self.transactions):
            if transaction.id == transaction_id:
                del self.transactions[i]
                return transaction_id
        raise ValueError('this transaction id not exist')
