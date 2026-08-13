class Employee:
    def __init__(self,basicsalary):
        self.basicsalary=basicsalary
class Manager(Employee):
    def __init__(self,basicsalary,management_bonus):
        super().__init__(basicsalary)
        self.management_bonus=management_bonus
    def calculateSalary(self):
        return self.basicsalary+self.management_bonus
class Developer(Employee):
    def __init__(self,basicsalary,coding_bonus):
        super().__init__(basicsalary)
        self.coding_bonus=coding_bonus
    def calculateSalary(self):
        return self.basicsalary+self.coding_bonus
class Designer(Employee):
    def __init__(self,basicsalary,design_bonus):
        super().__init__(basicsalary)
        self.design_bonus=design_bonus
    def calculateSalary(self):
        return self.basicsalary+self.design_bonus
developer = Developer("Riyaz", 50000, 10000)
designer = Designer("Shyam", 45000, 8000)
manager = Manager("Reena", 60000, 15000)

employees = [developer, designer, manager]
for employee in employees:
    print(employee.name, "Salary:", employee.calculateSalary())