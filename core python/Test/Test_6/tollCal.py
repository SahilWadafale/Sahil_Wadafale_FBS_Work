# Write a program which calculates toll calculation on some location following
# is data provided:
# Many vehicles goes through the toll every vehicle has to pay the basic
# toll + extra charges if any.
# two wheelers have to pay basic toll Rs 20 three wheelers have to pay
# 30 and four wheelers have to pay 40
# heavy veheicles i.e. Vehicles having wheels more than four, have to
# pay 60 Rs as basic toll
# extra charges :
# for two wheelers if no. of persons are more than two extra charge
# =10/person
# for three wheelers if no. of persons are more than 3 extra charge
# =20/person
# for four wheelers if no. of persons are more than 4 extra charge
# =40/person
# for heavy vehicle if no. of person are more than 6 extra charges
# =100/person.
# Show polymorphic behaviour in main. Main module should be
# designed in such way that toll should easily operate it through
# interactive menu driven program .
# Object of vehicle class should not be possible.


class TollMenu:
    def __init__(self):
        self.toll_calculator = TollCalculator()

    def display_menu(self):
        while True:
            print("\nToll Calculation Menu:")
            print("1. Add Two Wheeler")
            print("2. Add Three Wheeler")
            print("3. Add Four Wheeler")
            print("4. Add Heavy Vehicle")
            print("5. Calculate Total Toll")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                num_persons = int(input("Enter number of persons in Two Wheeler: "))
                vehicle = TwoWheeler(num_persons)
                self.toll_calculator.add_vehicle(vehicle)
                print(f"Two Wheeler added with {num_persons} persons.")
                print(f"Two Wheeler charge = {vehicle.calculate_toll()}.")
            elif choice == '2':
                num_persons = int(input("Enter number of persons in Three Wheeler: "))
                vehicle = ThreeWheeler(num_persons)
                self.toll_calculator.add_vehicle(vehicle)
                print(f"Three Wheeler added with {num_persons} persons.")
                print(f"Three Wheeler charge = {vehicle.calculate_toll()}.")
            elif choice == '3':
                num_persons = int(input("Enter number of persons in Four Wheeler: "))
                vehicle = FourWheeler(num_persons)
                self.toll_calculator.add_vehicle(vehicle)
                print(f"Four Wheeler added with {num_persons} persons.")
                print(f"Four Wheeler charge = {vehicle.calculate_toll()}.")

            elif choice == '4':
                num_persons = int(input("Enter number of persons in Heavy Vehicle: "))
                vehicle = HeavyVehicle(num_persons)
                self.toll_calculator.add_vehicle(vehicle)
                print(f"Heavy Vehicle added with {num_persons} persons.")
                print(f"Heavy Vehicle charge = {vehicle.calculate_toll()}.")

            elif choice == '5':
                total_toll = self.toll_calculator.calculate_total_toll()
                print(f"Total Toll Collected: Rs {total_toll}")
            elif choice == '6':
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")

class Vehicle:
    def __init__(self, num_persons):
        self.num_persons = num_persons

    def calculate_toll(self):
        raise NotImplementedError("Subclasses must implement this method")

class TwoWheeler(Vehicle):
    def calculate_toll(self):
        basic_toll = 20
        extra_charge = 0
        if self.num_persons > 2:
            extra_charge = (self.num_persons - 2) * 10
        return basic_toll + extra_charge


class ThreeWheeler(Vehicle):
    def calculate_toll(self):
        basic_toll = 30
        extra_charge = 0
        if self.num_persons > 3:
            extra_charge = (self.num_persons - 3) * 20
        return basic_toll + extra_charge


class FourWheeler(Vehicle):
    def calculate_toll(self):
        basic_toll = 40
        extra_charge = 0
        if self.num_persons > 4:
            extra_charge = (self.num_persons - 4) * 40
        return basic_toll + extra_charge


class HeavyVehicle(Vehicle):
    def calculate_toll(self):
        basic_toll = 60
        extra_charge = 0
        if self.num_persons > 6:
            extra_charge = (self.num_persons - 6) * 100
        return basic_toll + extra_charge

class TollCalculator:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def calculate_total_toll(self):
        total_toll = 0
        for vehicle in self.vehicles:
            total_toll += vehicle.calculate_toll()
        return total_toll

if __name__ == "__main__":
    toll_menu = TollMenu()
    toll_menu.display_menu()

