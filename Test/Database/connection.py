import mysql.connector

class Database:
    def get_connection():
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mohit123",
            database="bank_db"
        )
        return con