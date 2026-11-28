
from dao.account_dao import AccountDAO

class AccountService:

    def __init__(self):
        self.dao = AccountDAO()

    def create_account(self, acc):
        if acc[0] <= 0 or acc[2] < 0:
            return "Invalid account number or balance"
        if acc[3] not in ["Savings", "Current"]:
            return "Invalid account type"
        try:
            self.dao.create_account(acc)
            return "Account created successfully"
        except Exception:
            return "Account creation failed"

    def update_account(self, acc):
        if acc[2] < 0:
            return "Invalid balance"
        count = self.dao.update_account(acc)
        if count > 0:
            return "Account updated successfully"
        return "Account not found"

    def delete_account(self, acc_no):
        count = self.dao.delete_account(acc_no)
        if count > 0:
            return "Account deleted successfully"
        return "Account not found"

    def search_account(self, acc_no):
        return self.dao.search_account(acc_no)

    def display_accounts(self):
        return self.dao.display_accounts()

