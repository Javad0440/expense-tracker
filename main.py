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


def handle_add():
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
        return
    cli.show_add_result(transaction)


def handle_get():
    while True:
        transaction_id = cli.get_transaction_input()
        if transaction_id == 0:
            break
        try:
            transaction = get.execute(transaction_id)
            cli.get_show(transaction)
            break
        except ValueError as e:
            show_error(e)


def handle_get_all():
    transactions_list = get_all.execute()
    cli.get_all_show(transactions_list)


def handle_delete():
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


while True:
    choice = cli.home_page()
    if choice == 1:
        handle_add()
    elif choice == 2:
        handle_get()
    elif choice == 3:
        handle_get_all()
    elif choice == 4:
        handle_delete()
    elif choice == 5:
        print("Exiting the application. Goodbye!")
        break
