

from service.employee_service import EmployeeService

service = EmployeeService()

while True:

    print("\n======== EMPLOYEE PAYROLL MANAGEMENT SYSTEM ==========")
    print("1. Add Employee")
    print("2. Update Employee")
    print("3. Display All Employees")
    print("4. Department-wise Employee Report")
    print("5. Salary Increment")
    print("6. Display Highest Paid Employee")
    print("7. Display Employees Above Average Salary")
    print("8. Exit")
    print("========================================================")

    ch = int(input("Enter your choice: "))

    match ch:

        case 1:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Employee Name: ")
            dept = input("Enter Department: ")
            salary = float(input("Enter Salary: "))
            exp = int(input("Enter Experience: "))

            print(service.add_employee((emp_id, name, dept, salary, exp)))

        case 2:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter New Employee Name: ")
            salary = float(input("Enter New Salary: "))

            print(service.update_employee((emp_id, name, salary)))

        case 3:
            data = service.display_all()

            if data:
                print("\nEmployee ID | Name | Department | Salary | Experience")
                
                for emp in data:
                    print(emp[0], "|", emp[1], "|", emp[2], "|", emp[3], "|", emp[4])
            else:
                print("No employees found!")

        case 4:
            dept = input("Enter Department Name: ")
            result = service.department_report(dept)

            if result:
                data, total, avg = result

                print("\nEmployees in", dept, "Department")
                print("--------------------------------")

                for emp in data:
                    print(emp[0], "|", emp[1], "|", emp[3], "|", emp[4])

                print("Total Employees:", total)
                print("Average Salary:", format(avg, ".2f"))

            else:
                print("No employees found in this department!")

        case 5:
            dept = input("Enter Department Name: ")
            per = float(input("Enter Increment Percentage: "))

            result = service.salary_increment((dept, per))

            if result:
                print(result[0])
                print("Number of employees updated:", result[1])
            else:
                print("No employees found in this department!")

        case 6:
            data = service.highest_paid()

            if data:
                print("\nHighest Paid Employee Details")
                print("--------------------------------")

                for emp in data:
                    print("Employee ID:", emp[0])
                    print("Employee Name:", emp[1])
                    print("Department:", emp[2])
                    print("Salary:", emp[3])
                    print("Experience:", emp[4], "Years")
            else:
                print("No employees found!")

        case 7:
            data = service.above_average()

            if data:
                print("\nEmployees Having Salary Above Average")
                print("--------------------------------------")

                for emp in data:
                    print("\nEmployee ID:", emp[0])
                    print("Employee Name:", emp[1])
                    print("Department:", emp[2])
                    print("Salary:", emp[3])
                    print("Experience:", emp[4], "Years")
            else:
                print("No employees found above average salary!")

        case 8:
            print("Thank you for using Employee Payroll Management System!")
            break

        case _:
            print("Invalid choice!")

