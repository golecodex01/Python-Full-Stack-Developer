
from Database.connection import Database

class AccountDAO:

    def create_account(self, acc):
        con = Database.get_connection()
        cur = con.cursor()
        q = "INSERT INTO account VALUES(%s,%s,%s,%s)"
        cur.execute(q, acc)
        con.commit()
        con.close()

    def update_account(self, acc):
        con = Database.get_connection()
        cur = con.cursor()
        q = "UPDATE account SET holder_name=%s, balance=%s WHERE account_no=%s"
        cur.execute(q, (acc[1], acc[2], acc[0]))
        con.commit()
        count = cur.rowcount
        con.close()
        return count

    def delete_account(self, acc_no):
        con = Database.get_connection()
        cur = con.cursor()
        q = "DELETE FROM account WHERE account_no=%s"
        cur.execute(q, (acc_no,))
        con.commit()
        count = cur.rowcount
        con.close()
        return count

    def search_account(self, acc_no):
        con = Database.get_connection()
        cur = con.cursor()
        q = "SELECT * FROM account WHERE account_no=%s"
        cur.execute(q, (acc_no,))
        data = cur.fetchone()
        con.close()
        return data

    def display_accounts(self):
        con = Database.get_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM account")
        data = cur.fetchall()
        con.close()
        return data
