
# Q3.2 - Employee Management System with Polymorphism
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686


# ---------------- BASE CLASS ----------------

class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary: Rs.", round(self.calculate_salary(), 2))


# ---------------- FULL-TIME EMPLOYEE ----------------

class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Overriding calculate_salary()
    def calculate_salary(self):
        return (
            self.base_salary
            + self.hra
            + self.da
            + self.bonus
        )

    # Overriding display_info()
    def display_info(self):
        print("\n----- FULL-TIME EMPLOYEE -----")
        super().display_info()
        print("HRA: Rs.", self.hra)
        print("DA: Rs.", self.da)
        print("Bonus: Rs.", self.bonus)


# ---------------- PART-TIME EMPLOYEE ----------------

class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super().__init__(
            emp_id, name, department, 0
        )

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Overriding calculate_salary()
    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    # Overriding display_info()
    def display_info(self):
        print("\n----- PART-TIME EMPLOYEE -----")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Hourly Rate: Rs.", self.hourly_rate)
        print("Hours Worked:", self.hours_worked)
        print("Monthly Salary: Rs.", round(self.calculate_salary(), 2))


# ---------------- INTERN ----------------

class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance_factor):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Overriding calculate_salary()
    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    # Overriding display_info()
    def display_info(self):
        print("\n----- INTERN -----")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Fixed Stipend: Rs.", self.stipend)
        print("Attendance Factor:", self.attendance_factor)
        print("Monthly Salary: Rs.", round(self.calculate_salary(), 2))


# ---------------- PAYROLL REPORT ----------------

def generate_payroll_report(employees):

    total_expenditure = 0

    print("\n")
    print("=" * 65)
    print("                 MONTHLY PAYROLL REPORT")
    print("=" * 65)

    print("{:<10} {:<15} {:<15} {:>15}".format(
        "ID", "Name", "Type", "Salary (Rs.)"
    ))

    print("-" * 65)

    # Polymorphism: same method, different salary calculations
    for employee in employees:

        salary = employee.calculate_salary()
        total_expenditure += salary

        if isinstance(employee, FullTimeEmployee):
            emp_type = "Full-Time"

        elif isinstance(employee, PartTimeEmployee):
            emp_type = "Part-Time"

        else:
            emp_type = "Intern"

        print("{:<10} {:<15} {:<15} {:>15.2f}".format(
            employee.emp_id,
            employee.name,
            emp_type,
            salary
        ))

    print("-" * 65)

    print("Total Employees:", len(employees))
    print("Total Monthly Expenditure: Rs.",
          round(total_expenditure, 2))

    print("=" * 65)


# ---------------- MAIN PROGRAM ----------------

employees = []

while True:

    print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Add Intern")
    print("4. Display All Employees")
    print("5. Generate Monthly Payroll Report")
    print("0. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            base_salary = float(input("Enter Base Salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter Bonus: "))

            if min(base_salary, hra, da, bonus) < 0:
                print("Salary components cannot be negative.")
                continue

            employee = FullTimeEmployee(
                emp_id, name, department,
                base_salary, hra, da, bonus
            )

            employees.append(employee)
            print("Full-Time Employee added successfully!")

        elif choice == "2":

            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            hourly_rate = float(input("Enter Hourly Rate: "))
            hours_worked = float(input("Enter Monthly Hours Worked: "))

            if hourly_rate < 0 or hours_worked < 0:
                print("Rate and hours cannot be negative.")
                continue

            employee = PartTimeEmployee(
                emp_id, name, department,
                hourly_rate, hours_worked
            )

            employees.append(employee)
            print("Part-Time Employee added successfully!")

        elif choice == "3":

            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            stipend = float(input("Enter Fixed Stipend: "))
            attendance = float(input(
                "Enter Attendance Factor (0 to 1): "
            ))

            if stipend < 0 or not 0 <= attendance <= 1:
                print("Invalid stipend or attendance factor.")
                continue

            employee = Intern(
                emp_id, name, department,
                stipend, attendance
            )

            employees.append(employee)
            print("Intern added successfully!")

        elif choice == "4":

            if not employees:
                print("No employee records available.")

            else:
                for employee in employees:
                    employee.display_info()

        elif choice == "5":

            if not employees:
                print("No employees available for payroll.")

            else:
                generate_payroll_report(employees)

        elif choice == "0":

            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input! Please enter numeric values correctly.")
