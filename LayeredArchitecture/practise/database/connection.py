import mysql.connector as db 
class Database:
    def get_connection(self):

        con=db.connect(host="localhost",user="root",password="mohit123",database="practiceEmployee")
        return con
           
    def close_connection(self,con):
        if con.is_connected():
            con.close()
            print("Connection Closed ")
            

    
    
    