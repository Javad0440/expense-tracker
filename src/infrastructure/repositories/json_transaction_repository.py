from src.application.repositories.transaction_repository import TransactionRepository
from src.domain.transaction import Transaction, TransactionType
from src.application.exceptions.custom_exceptions import DuplicateTransactionError, TransactionNotFoundError
from src.config.setting import DATABASE_PATH
from decimal import Decimal
from datetime import datetime
import json
import logging

logger = logging.getLogger(__name__)


class JsonTransactionRepository(TransactionRepository):
    def __init__(self, path=DATABASE_PATH):
        self.path = path

    def add(self, transaction):
        listdata = self._load()
        existing_ids = [i['id'] for i in listdata]
        if transaction.id in existing_ids:
            logger.warning(f"Transaction already exists id={transaction.id}")
            raise DuplicateTransactionError('Transaction Already Exists')
        else:
            temp = self.transaction_to_dict(transaction)
            listdata.append(temp)
            self._save(listdata)

    def get(self, transaction_id):
        if not isinstance(transaction_id, int):
            logger.warning(f"transaction_id must be integer")
            raise ValueError('transaction_id must be integer')
        else:
            listdata = self._load()
            existing_ids = [i['id'] for i in listdata]
            if transaction_id in existing_ids:
                index = existing_ids.index(transaction_id)
                return self.dict_to_transaction(listdata[index])
            else:
                logger.warning(
                    f"this transaction id not exist id={transaction_id}")
                raise TransactionNotFoundError('this transaction id not exist')

    def get_all(self):
        listdict = self._load()
        listtransaction = []
        for dictdata in listdict:
            listtransaction.append(self.dict_to_transaction(dictdata))
        return listtransaction

    def delete(self, transaction_id):
        if not isinstance(transaction_id, int) or transaction_id <= 0:
            logger.warning(f"transaction_id must be a positive integer")
            raise ValueError('transaction_id must be a positive integer')
        listdata = self._load()
        existing_ids = [i['id'] for i in listdata]
        if transaction_id in existing_ids:
            index = existing_ids.index(transaction_id)
            listdata.pop(index)
            self._save(listdata)
        else:
            logger.warning(
                f"this transaction id not exist id={transaction_id}")
            raise TransactionNotFoundError('this transaction id not exist')

    @staticmethod
    def transaction_to_dict(transaction):
        if transaction.tr_type == TransactionType.INCOME:
            temp_tr_type = 'income'
        elif transaction.tr_type == TransactionType.EXPENSE:
            temp_tr_type = 'expense'

        dictdata = {
            "id": transaction.id,
            "tr_type": temp_tr_type,
            "amount": str(transaction.amount),
            "category": transaction.category,
            "description": transaction.description,
            "date": transaction.date.isoformat()
        }
        return dictdata

    @staticmethod
    def dict_to_transaction(dictdata):
        if dictdata['tr_type'] == 'income':
            temp_tr_type = TransactionType.INCOME
        elif dictdata['tr_type'] == 'expense':
            temp_tr_type = TransactionType.EXPENSE

        transaction = Transaction(
            dictdata['id'],
            temp_tr_type,
            Decimal(dictdata['amount']),
            dictdata['category'],
            dictdata['description'],
            datetime.fromisoformat(dictdata['date'])
        )
        return transaction

    def _save(self, listdata):
        with open(self.path, 'w') as f:
            json.dump(listdata, f)

    def _load(self):
        try:
            with open(self.path, 'r') as f:
                listdata = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            listdata = []
        return listdata
