# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 3
# Question No: 3.2

# Employee payroll system demonstrating inheritance and polymorphism
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []
count = int(input("How many employees? "))
for _ in range(count):
    kind = input("Type (full/part/intern): ").strip().lower()
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    dept = input("Department: ")
    if kind == "full":
        base = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, dept, base, hra, da, bonus))
    elif kind == "part":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))
    elif kind == "intern":
        stipend = float(input("Fixed stipend: "))
        factor = float(input("Attendance factor (0 to 1): "))
        employees.append(Intern(emp_id, name, dept, stipend, max(0, min(1, factor))))
    else:
        print("Unknown type; employee skipped.")

print("\n===== MONTHLY PAYROLL =====")
total = 0
for employee in employees:
    salary = employee.calculate_salary()
    total += salary
    print(employee.display_info(), "| Monthly salary:", round(salary, 2))
print("Total monthly expenditure:", round(total, 2))
