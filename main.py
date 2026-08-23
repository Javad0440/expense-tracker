from src.infrastructure.repositories.json_transaction_repository import JsonTransactionRepository
from src.application.use_cases import create_transaction, get_all_transactions, get_transaction, delete_transaction
from src.presentation import cli
from src.config.logging_config import setup_logging
repo = JsonTransactionRepository()
create = create_transaction.CreateTransaction(repo)
get = get_transaction.GetTransaction(repo)
get_all = get_all_transactions.GetAllTransactions(repo)
dele = delete_transaction.DeleteTransaction(repo)

setup_logging()


def show_error(message):
    print(f"❌ Error: {message}")


while True:
    choice = cli.home_page()
    if choice == 1:
        transaction_details = cli.add_input()
        try:
            transaction = create.execute(transaction_details['id'],
                                         transaction_details['tr_type'],
                                         transaction_details['amount'],
                                         transaction_details['category'],
                                         transaction_details['description'],
                                         transaction_details['date'])
        except ValueError as e:
            show_error(e)
            continue
        cli.show_add_result(transaction)
    elif choice == 2:
        while True:
            id = cli.get_transaction_input()
            if id == 0:
                break
            try:
                transaction = get.execute(id)
                cli.get_show(transaction)
                break
            except ValueError as e:
                show_error(e)
    elif choice == 3:
        transactions_list = get_all.execute()
        cli.get_all_show(transactions_list)
    elif choice == 4:
        while True:
            id = cli.delete_transaction_input()
            if id == 0:
                print("Delete operation canceled.")
                break
            try:
                dele.execute(id)
                cli.delete_transaction_result()
                break
            except ValueError as e:
                show_error(e)
    elif choice == 5:
        print("Exiting the application. Goodbye!")
        break
