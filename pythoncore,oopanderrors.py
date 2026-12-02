import csv
class InvalidSalaryError(Exception):
    pass
def bonus(salary, rate=0.1, *extras, **options):
    total = (salary * rate) + sum(extras)
    cap = options.get("cap")
    if cap is not None and total > cap:
        return cap
    return total
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary
    def annul_salary(self):
        return self.salary * 12
    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def get_details(self):
        return f"Manager: {self.name}, salary: {self.salary}, Team Size: {self.team_size}" 
employees = []
with open("employees.csv", mode="r", newline="") as file:
          reader = csv.DictReader(file)
          for row in reader:
               row["id"] = int(row["id"])
               row["salary"] = int(row["salary"])
               employees.append(row)
above_50000 = [emp["name"] for emp in employees if emp["salary"] > 50000]
print(f"Above 50000: {above_50000}")
raised_salaries = list(map(lambda emp: round(emp["salary"] * 1.10, 2), employees))
chennai_names = [
     emp["name"] for emp in filter(lambda emp: emp["city"] == "Chennai", employees)
]
print(f"Chennai: {chennai_names}")
sample_salaries = [0, 50000, 75000, 90000, 65000]
for sal in sample_salaries:
     if sal == 0:
          continue
     if sal > 85000:
          break
try:
     bad_emp = Employee("Test", -500) 
except InvalidSalaryError as e:
     print(f"Error: {e}")
finally:
     print("Validation finished")
                     



               
    

