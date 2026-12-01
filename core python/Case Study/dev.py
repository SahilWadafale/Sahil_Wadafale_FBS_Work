from Emp import Employee

class Developer(Employee):
    def __init__(self, eid, name, basic_sal, bonus):
        super()._init_(eid, name, basic_sal)
        self.bonus = bonus

    def get_bonus(self):
        return self.bonus

    def set_bonus(self, bonus):
        if bonus > 0:
            self.bonus = bonus
        else:
            print("Invalid bonus amount!")

    def cal_sal(self):
        return self.basic_sal + self.bonus

    def __str__(self):
        return f"ID : {self.eid}, Name : {self.name}, Salary : {self.basic_sal}, Bonus : {self.bonus}, Total : {self.cal_sal()}"