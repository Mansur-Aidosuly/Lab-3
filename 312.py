class Employee:
    def __init__(self, status, name, salary, bonus = 1):
        self.status = status
        self.name = name
        self.salary = salary
        self.bonus = bonus

class Calculator(Employee):
    def WhichBonus(self):
        if self.status == "Manager":
            self.salary = self.salary * (1 + (self.bonus/100))
        elif self.status == "Developer":
            self.salary = self.salary + (self.bonus * 500)
        else:
            self.salary = self.salary

        print(f"Name: {self.name}, Total: {self.salary:.2f}")

data = input().split()
status = data[0]
name = data[1]
salary = data[2]
bonus = data[3] if status != "Intern" else 1
s = Calculator(status, name, int(salary), int(bonus))
s.WhichBonus()