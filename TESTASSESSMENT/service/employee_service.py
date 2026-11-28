

from dao.employeedao import EmployeeDAO

class EmployeeService:

    def __init__(self):
        self.dao = EmployeeDAO()

    def add_employee(self, emp):
        if emp[0] <= 0 or emp[3] < 0 or emp[4] < 0:
            return "Invalid employee details!"

        try:
            self.dao.add_employee(emp)
            return "Employee added successfully "
        except Exception:
            return "Employee ID already exist "

    def update_employee(self, emp):
        if emp[2] < 0:
            return "Salary cannot be negative  "

        count = self.dao.update_employee(emp)

        if count > 0:
            return "Employee details updated successfully!"
        return "Employee not found"

    def display_all(self):
        return self.dao.display_all()

    def department_report(self, dept):
        data = self.dao.department_report(dept)

        if not data:
            return None

        total = len(data)
        avg = sum(float(emp[3]) for emp in data) / total

        return data, total, avg

    def salary_increment(self, data):
        if data[1] < 0:
            return "Increment percentage cannot be negative!"

        count = self.dao.salary_increment(data)

        if count > 0:
            return "Salary increment applied successfully!", count
        return None

    def highest_paid(self):
        return self.dao.highest_paid()

    def above_average(self):
        return self.dao.above_average()

