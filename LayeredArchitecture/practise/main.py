from service.employeeservices import EmployeeServices
from model.Employee import Employee
print("!!!!!!!!!!!!!!!Employee Management System !!!!!!!!!")
service=EmployeeServices()
while True:
    print("1.Add Employee ")
    print("2.Display All  Employees ")
    print("3.Update Employee ")
    print("4.Search  Employee by id  ")
    print("5.Delete Employee ")
    print("6.Exit .........")
    
    ch=int(input("Enter your Choice : "))
    match ch:
        case 1:
            id=int(input("Enter Employee id : "))
            name=input("Enter Employee Name : ")
            salary=float(input("Enter Employee Salary "))
            dept=input("Enter Employee Department ")
            employee=Employee(id,name,salary,dept)
            service.add_employee(employee)

        case 2 : 
            service.display_allEmployees()

        case 3: 
            id=int(input("Enter Employee id : "))
            name=input("Enter Employee Name : ")
            salary =float(input("ENter Employee Salary : "))
            dept=input("Enter Department name : ")
            employee=Employee(id,name,salary,dept)
            service.updateEmployee(employee)

        case 4: 
            id=int(input("Enter Employee Id "))
            service.search_employeebyid(id)

        case 5 : 
            id=int(input("Enter Employee Id to delete "))
            service.deleteEmployee(id )
        case 6:
            print("Application Closed SuccessFully ")
            break

        case __:
            print("PLease Select Valid Choice ")
            