import mysql.connector as db 
class Database:
    def get_connection(self):
        conn=db.connect(
              host="localhost",
              user="root",
              password="mohit123",
              database="EmployeeManagementLA")
        return conn

    def close_connection(self,conn):
        if conn.is_connected():
            conn.close()
            print("Connection Closed ")



    