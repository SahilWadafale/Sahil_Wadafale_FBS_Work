from Emp import Employee

class Hr(Employee):
    def __init__(self, eid, name, basic_sal, comission):
        super()._init_(eid, name, basic_sal)
        self.comission = comission

    def get_comission(self):
        return self.comission

    def set_comission(self, com):
        if com > 0:
            self.comission = com
        else:
            print("Invalid comission amount!")

    def cal_sal(self):
        return self.basic_sal + self.comission

    def __str__(self):
        return f"ID : {self.eid}, Name : {self.name}, Salary : {self.basic_sal}, Comission : {self.comission}, Total : {self.cal_sal()}"