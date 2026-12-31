class company:
    def __init__(self,employee_name,employee_id,salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary
    def employee1(self):
        print("the employee Name is: "+self.employee_name)
    def employee2(self):
        print("the employee_id is: "+self.employee_id)
    def employee3(self):
        print("the salary is: "+self.salary)

c1 = company("Arun","123DA12","1500000")
c1.employee1()
c1.employee2()
c1.employee3()
c2 = company("kaviraman","1234567","1500000")
c2.employee1()
c2.employee2()
c2.employee3()