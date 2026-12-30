"""Employee Management System with PF, using classes, objects and nested classes."""


class Company:
    class Employee:                                  # nested class
        class Job:                                   # class nested inside Employee
            def __init__(self, department, salary):
                self.department = department
                self.salary = salary

            def pf_rate(self):                       # PF conditions
                if self.salary > 5000:               # nested if
                    if self.salary > 10000:
                        if self.salary > 25000:
                            return 25
                        return 10
                    return 5
                return 0

            def pf_amount(self):
                return self.salary * self.pf_rate() / 100

        def __init__(self, emp_id, name, department, salary):
            self.emp_id = emp_id
            self.name = name
            self.job = self.Job(department, salary)

        def show(self):
            pf = self.job.pf_amount()
            print(f"{self.emp_id:<6}{self.name:<10}{self.job.department:<12}"
                  f"{self.job.salary:>10.2f}{self.job.pf_rate():>5}%"
                  f"{pf:>10.2f}{self.job.salary - pf:>12.2f}")

    def __init__(self, name):
        self.name = name
        self.employees = {}

    def add_employee(self, emp_id, name, department, salary):
        self.employees[emp_id] = self.Employee(emp_id, name, department, salary)

    def show(self, employees):
        print(f"\n{'ID':<6}{'Name':<10}{'Department':<12}{'Salary':>10}"
              f"{'PF%':>6}{'PF':>10}{'Net Salary':>12}")
        for employee in employees:
            employee.show()

    def total(self):
        salary = sum(e.job.salary for e in self.employees.values())
        pf = sum(e.job.pf_amount() for e in self.employees.values())
        self.show(self.employees.values())
        print(f"\nTotal employees : {len(self.employees)}")
        print(f"Total salary    : {salary:.2f}")
        print(f"Total PF        : {pf:.2f}")
        print(f"Total net salary: {salary - pf:.2f}")


def read_number(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
        except ValueError:
            pass
        print("Enter a whole number (0 or more).")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This cannot be empty.")


def main():
    company = Company("ABC Technologies")
    company.add_employee(101, "Aman", "IT", 55000)
    company.add_employee(102, "Priya", "HR", 45000)
    company.add_employee(103, "Rahul", "Sales", 40000)
    company.add_employee(104, "Neha", "Finance", 60000)
    company.add_employee(105, "Karan", "Marketing", 48000)
    company.show(company.employees.values())

    while True:
        command = input("\nType add, delete, update, select, view, total or exit: ")
        command = command.strip().lower()

        if command in ("add", "delete", "update", "select"):
            emp_id = read_number("Employee ID: ")
            if command == "add":
                if emp_id in company.employees:
                    print("ID already exists.")
                    continue
            elif emp_id not in company.employees:
                print("Employee not found.")
                continue

            if command == "delete":
                del company.employees[emp_id]
                print("Employee deleted.")
            elif command == "select":
                company.show([company.employees[emp_id]])
            else:                                    # add or update
                name = read_text("Name: ")
                department = read_text("Department: ")
                salary = read_number("Salary: ")
                company.add_employee(emp_id, name, department, salary)
                print("Employee saved.")
        elif command in ("view", "show"):
            company.show(company.employees.values())
        elif command == "total":
            company.total()
        elif command == "exit":
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
