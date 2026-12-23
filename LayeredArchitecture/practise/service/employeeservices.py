from dao.employeedao import Employeedao

class EmployeeServices:
    def add_employee(self,employee):
        if employee.id<=0:
            print("Employee Id Must Positive ")
            return 
        if employee.name.strip()=="":
            print("Employee name cant be Empty... ")
            return 
        print("Service : Processing Employee ")
        dao=Employeedao()
        dao.save_employee(employee)
        print("Employee saved Successfully ")

    def display_allEmployees(self):
        dao=Employeedao()
        employees=dao.get_AllEmployee()
        if len(employees)==0:
            print("No Employee Found ")
            return 
        for employee in employees:
            print("ID : ",employee.id)
            print("Name  : ",employee.name)
            print("Salary  : ",employee.salary)
            print("Dept : ",employee.dept)
        print("All Employees Displayed Successfully ")

    def search_employeebyid(self,id):
        dao=Employeedao()
        employee=dao.get_employeebyid(id)
        if employee is None :
            print("No Employee Found ")
        else:
            print(employee.id)
            print(employee.name)
            print(employee.salary)
            print(employee.dept)

    def deleteEmployee(self,id ):
        dao=Employeedao()
        affectedrow=dao.delete_employee(id)
        if affectedrow >0:
            print("Employee Deleted SuccessFully  ")
        else:
            print("No Record Found " )

    def updateEmployee(self,Employee):
        dao=Employeedao()
        if Employee.name.strip()=="":
            print("Employee name cant be Empty ")
        affectedrow=dao.updateEmployee(Employee)
        if affectedrow>0:
            print("Employee Updated SuccessFully ")
        else:
            print("No Employee Updated !!!!!!!!!!")

    



    

