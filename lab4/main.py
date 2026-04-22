class Employee:
    def __init__(self, name, position, hours_worked, hourly_rate):
        self.name = name
        self.position = position
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

    def print_info(self):
        print(f"Name: {self.name}")
        print(f"Position: {self.position}")
        print(f"Hours worked: {self.hours_worked}")
        print(f"Hourly rate: {self.hourly_rate}")
        print(f"Salary: {self.calculate_salary()}")
employees = []


def addEmployee(name, position, hours_worked, hourly_rate):
    employee = Employee(name, position, hours_worked, hourly_rate)
    employees.append(employee)


def calculateSalary(employee):
    return employee.calculate_salary()


def printEmployeeInfo(employee):
    employee.print_info()


# Example usage
if __name__ == "__main__":
    addEmployee("Ivan", "Developer", 160, 10)
    addEmployee("Anna", "Manager", 150, 12)

    for emp in employees:
        printEmployeeInfo(emp)
        print("-" * 20)
