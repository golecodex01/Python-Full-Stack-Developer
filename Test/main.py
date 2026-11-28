
from service.account_services import AccountService

service = AccountService()

while True:
    print("\n1. Create Account")
    print("2. Update Account")
    print("3. Delete Account")
    print("4. Search Account")
    print("5. Display All Accounts")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    match ch:

        case 1:
            acc_no = int(input("Enter account number: "))
            name = input("Enter holder name: ")
            balance = float(input("Enter balance: "))
            acc_type = input("Enter account type: ")
            print(service.create_account((acc_no, name, balance, acc_type)))

        case 2:
            acc_no = int(input("Enter account number: "))
            name = input("Enter new holder name: ")
            balance = float(input("Enter new balance: "))
            print(service.update_account((acc_no, name, balance)))

        case 3:
            acc_no = int(input("Enter account number: "))
            print(service.delete_account(acc_no))

        case 4:
            acc_no = int(input("Enter account number: "))
            data = service.search_account(acc_no)
            if data:
                print(data)
            else:
                print("Account not found")

        case 5:
            data = service.display_accounts()
            for acc in data:
                print(acc)

        case 6:
            print("Thank you!")
            break

        case _:
            print("Invalid choice")




# CREATE DATABASE bank_db;
# USE bank_db;
#
# CREATE TABLE account(
#     account_no INT PRIMARY KEY,
#     holder_name VmARCHAR(50),
#     balance DECIMAL(10,2),
#     account_type VARCHAR(20)
# );
#
# INSERT INTO account VALUES
# (1001,'Amit',25000,'Savings'),
# (1002,'Rahul',40000,'Current'),
# (1003,'Priya',15000,'Savings'),
# (1004,'Neha',55000,'Savings'),
# (1005,'Rohit',30000,'Current');