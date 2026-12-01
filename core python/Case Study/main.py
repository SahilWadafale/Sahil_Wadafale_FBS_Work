from empmanage import EmpManage
class Main:
    def showMenu(self):
        em = EmpManage()
        while True:
            print("1. Add Emp")
            print("2. Display Emp")
            print("3. Search Emp")
            print("4. Update Emp")
            print("5. Delete Emp")
            print("6. Exit.....")
            choice = int(input("Enter your choice"))

            if choice == 1:
                em.addEmp()
            elif choice == 2:
                em.displayEmp()
            elif choice == 3:
                em.searchEmp()
            elif choice == 4:
                em.updateEmp()
            elif choice == 5:
                em.deleteEmp()
            elif choice == 6:
                print("Thank you aap ghar ja sakte ho!!!")
                break
            else:
                print("Invalid Input!!!")

m = Main()
m.showMenu()
