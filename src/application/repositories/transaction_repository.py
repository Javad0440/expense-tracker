from abc import ABC, abstractmethod


class TransactionRepository(ABC):

    @abstractmethod
    def add(self, transaction):
        pass

    @abstractmethod
    def get(self, transaction_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def delete(self, transaction_id):
        pass
