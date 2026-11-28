import mysql.connector

class Database:

    def get_connection():
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mohit123",
            database="employee_db2"
        )
        return con
    
    print("Connection Established SuccessFully ")

