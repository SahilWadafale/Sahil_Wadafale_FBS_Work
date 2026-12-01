class student:
    sCount=0
    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks
        self.sCount+=1

    def setRollno(self,rollno):
        self.rollno=rollno

    def getRollno(self):
        return self.rollno

    def setName(self,name):
        self.name=name

    def getName(self):
        return self.name

    def setMarks(self,marks):
        self.marks=marks

    def getMarks(self):
        return self.marks

    @staticmethod
    def login():
        print("Login Successful")

    def display(self):
        print("Rollno:",self.rollno)
        print("Name:",self.name)
        print("Marks:",self.marks)

class placedStd(student):
    def __init__(self,rollno,name,marks,company):
        super().__init__(rollno,name,marks)
        self.company=company

    def setCompany(self,company):
        self.company=company

    def getCompany(self):
        return self.company

    def display(self):
        super().display()
        print("Company:",self.company)


s1 = student(101,"Sahil",90)
s2 = placedStd(102,"sumit",85,"TCS")
s1.display()
s2.display()


# s1.setRollno(102)
# s1.setName("Rahul")

# s1.display()