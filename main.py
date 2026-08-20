from src.infrastructure.repositories.json_transaction_repository import JsonTransactionRepository
from src.application.use_cases import create_transaction, get_all_transactions, get_transaction, delete_transaction
repo = JsonTransactionRepository()

create = create_transaction.CreateTransaction(repo)
create.execute()

get = get_transaction.GetTransaction(repo)
get.execute()

get_all = get_all_transactions.GetAllTransactions(repo)
get_all.execute()

dele = delete_transaction.DeleteTransaction(repo)
dele.execute()
