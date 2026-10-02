# converte distance in feet and inches into meter and cm 

feet = int(input("Enter feet:"))
inches = int(input("Enter inches:"))

final_inches = (feet*12) + inches

centimeter = final_inches * 2.54

meter = centimeter / 100

print("meter=> ",meter, "AND", "Centimeter=> ",centimeter)