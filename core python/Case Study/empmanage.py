from hr import Hr
from dev import Developer


class EmpManage:
    empdetails={}
    def addEmp(self):
        emp=None
        eid=int(input("Enter Employee ID: "))
        if eid in EmpManage.empdetails:
            print("Employees already exists.")
        else:   
            ename=input("Enter name of Employees: ")
            sal=float(input("Enter salary of Employees: "))
            ch=int(input("1. for HR \n2. for Dev"))
            if ch == 1:
                com=float(input("Enter the commition of HR: "))
                emp=Hr(eid,ename,sal,com)
            elif ch == 2:
                bonus=float(input("Enter the bonus of Devloper: "))
                emp=Developer(eid,ename,sal,bonus)

            else:
                print("Invalid choice.")

            EmpManage.empdetails[eid]=emp
            print("Employee added successfully...!")

    def displayEmp(self):
        if not EmpManage.empdetails:
            print("Emp not Exits")
        else:
            for value in EmpManage.empdetails.values():
                print(f"{value}")
    def searchEmp(self):
        eid = int(input("Enter the ID of emp: "))
        if eid in EmpManage.empdetails:
            print(EmpManage.empdetails[eid])
        else:
            print("Employee ID is not found!!")

    def updateEmp(self):
        eid = int(input("Enter the ID of emp: "))
        if eid in EmpManage.empdetails:
            newName = input("Enter the updated name of employee :")
            EmpManage.empdetails[eid].setName(newName)
            print("Employee name updated successfully!!")

    def deleteEmp(self):
        eid = int(input("Enter the ID of emp: "))
        if eid in EmpManage.empdetails:
            print(f"Employee with {eid}id is Deleted Sucussfully!!")
            del EmpManage.empdetails[eid]
        else:
            print("Employee not Exist....")
            return


