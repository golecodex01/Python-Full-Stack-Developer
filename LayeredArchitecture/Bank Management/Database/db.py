import mysql.connector
class Database:
    def get_connection(self):
        con=mysql.connector.connect(
           host="localhost",
           user="root",
           password="mohit123",
           database="banking_db"
        )
        return con