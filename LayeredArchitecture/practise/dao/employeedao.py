from database.connection import Database
from model.Employee import Employee

class Employeedao:


    def save_employee(self,Employee):
        print("DAO: layer ")
        db=Database()
        con=db.get_connection()
        cur=con.cursor()
        query="insert into Employee(id,name,salary,dept) values (%s,%s,%s,%s)"
        values=(Employee.id,Employee.name,Employee.salary,Employee.dept)
        cur.execute(query,values)
        con.commit()
        cur.close()
        con.close()
        print("Data Inserted Successfully ")

    def get_AllEmployee(self):
        db=Database()
        con=db.get_connection()
        cur=con.cursor()
        query="select * from Employee "
        cur.execute(query,)
        result=cur.fetchall()
        employees=[]
        for row in result:
            employee=Employee(row[0],row[1],row[2],row[3])
            employees.append(employee)
            
        print("Data Printed SuccessFully ")
        con.close()
        cur.close()
        return employees

    def get_employeebyid(self,id):
        db=Database()
        con=db.get_connection()
        cur=con.cursor()
        query="select * from Employee where id=%s "
        cur.execute(query,(id,))
        row=cur.fetchone()
        cur.close()
        con.close()

        if row is not None:
            employe=Employee(row[0],row[1],row[2],row[3])
            return  employe
        return None

    def updateEmployee(self,Employee):
        db=Database()
        con=db.get_connection()
        cur=con.cursor()
        query="update Employee set name=%s , salary=%s,dept=%s where id=%s "
        cur.execute(query,(Employee.name,Employee.salary,Employee.dept,Employee.id))
        con.commit()
        affectedrow=cur.rowcount
        cur.close()
        con.close()
        print("Updated SuccessFully ") 
        return affectedrow

    def delete_employee(self,id):
        db=Database()
        con=db.get_connection()
        cur=con.cursor()
        query="delete from Employee where id =%s "
        cur.execute(query,(id,))
        con.commit()
        affectedrow=cur.rowcount
        cur.close()
        con.close()
        return affectedrow
    


        