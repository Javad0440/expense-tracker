from datetime import datetime
from decimal import Decimal, InvalidOperation
from src.domain.transaction import TransactionType


def home_page():
    print("""
================================
        Expense Tracker
================================

1. Add transaction
2. Get transaction
3. Get all transactions
4. Delete transaction
5. Exit""")
    while True:
        try:
            return int(input())
        except ValueError:
            print("❌ Invalid input. Please enter a number between 1 and 5.")


def add_input():
    inp = {}
    print("please enter the ID of your transaction: (it must be posetive integer)")
    while True:
        try:
            temp = int(input())
            if temp <= 0:
                raise ValueError
            inp['id'] = temp
            break
        except ValueError:
            print('❌ Invalid id')
            print('please enter a valid id:')

    print("please enter Type of your transaction: (income / expense)")
    while True:
        temp = input()
        if temp == 'income':
            inp['tr_type'] = TransactionType.INCOME
            break
        elif temp == 'expense':
            inp['tr_type'] = TransactionType.EXPENSE
            break
        else:
            print('❌ Invalid type')
            print('please enter income / expense:')

    print("please enter the amount of your transaction: (it must be posetive)")
    while True:
        try:
            temp = Decimal(input())
            if temp <= 0:
                raise ValueError
            inp['amount'] = temp
            break
        except (ValueError, InvalidOperation):
            print('❌ Invalid amount')
            print('please enter a valid amount: (posetive number)')

    print("please enter the category of your transaction: ")
    temp = input()
    while True:
        if temp == "":
            print("please enter the category of your transaction: ")
            temp = input()
        else:
            inp['category'] = temp
            break

    print("please enter the description of your transaction: (optienal)")
    inp['description'] = input()

    inp['date'] = datetime.now()
    return inp


def get_transaction_input():
    print("please enter the ID of your transaction: (it must be posetive integer)")
    while True:
        try:
            temp = int(input())
            if temp <= 0:
                raise ValueError
            return temp
        except ValueError:
            print('❌ Invalid id')
            print('please enter a valid id:')


def get_show(transaction):
    print(f"""
ID: {transaction.id}
Type: {transaction.tr_type}
Amount: {transaction.amount}
Category: {transaction.category}
Description: {transaction.description}
Date: {transaction.date}""")


def get_all_show(transactions):
    """ID    Type      Amount    Category  date
    -------------------------------------------
    1     Income    1000      Salary
    2     Expense   250       Food
    3     Expense   100       Transport"""
    if not transactions:
        print("No transactions found.")
    else:
        print(f"{'ID':<5}{'Type':<10}{'Amount':<10}{'Category':<15}{'Date':<20}")
        print("-" * 80)
        for transaction in transactions:
            print(f"{transaction.id:<5}{transaction.tr_type.value:<10}{transaction.amount:<10}{transaction.category:<15}{transaction.date:<20}")


def delete_transaction_input():
    print("please enter the ID of your transaction: (it must be posetive integer)")
    while True:
        try:
            temp = int(input())
            if temp < 0:
                raise ValueError
            return temp
        except ValueError:
            print('❌ Invalid id')
            print(
                'please enter a valid id:(you can enter 0 to cancel the delete operation)')


def delete_transaction_result(transaction):
    if transaction is None:
        print("❌ Transaction not found.")
    else:
        print(f"✅ Transaction with ID {transaction.id} has been deleted.")


def show_add_result(transaction):
    if transaction is None:
        print("❌ Transaction with this ID already exists.")
    else:
        print(f"✅ Transaction with ID {transaction.id} has been added.")
