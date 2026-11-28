
from database.connection import Database

class EmployeeDAO:

    def add_employee(self, emp):
        con = Database.get_connection()
        cur = con.cursor()
        q = "insert into employee values(%s,%s,%s,%s,%s)"
        cur.execute(q, emp)
        con.commit()
        con.close()

   
    
    def update_employee(self, emp):
        con = Database.get_connection()
        cur = con.cursor()
        q = "update employee SET emp_name=%s, salary=%s WHERE emp_id=%s"
        cur.execute(q, (emp[1], emp[2], emp[0]))
        con.commit()
        count = cur.rowcount
        con.close()
        return count

    def display_all(self):
        con = Database.get_connection()
        cur = con.cursor()
        cur.execute("select * from employee order BY salary ASC")
        data = cur.fetchall()
        con.close()
        return data

    def department_report(self, dept):
        con = Database.get_connection()
        cur = con.cursor()
        q = "select * from employee WHERE department=%s"
        cur.execute(q, (dept,))
        data = cur.fetchall()
        con.close()
        return data

    def salary_increment(self, data):
        con = Database.get_connection()
        cur = con.cursor()
        q = "update employee SET salary=salary+(salary*%s/100) WHERE department=%s"
        cur.execute(q, (data[1], data[0]))
        con.commit()
        count = cur.rowcount
        con.close()
        return count

     


  
    






















