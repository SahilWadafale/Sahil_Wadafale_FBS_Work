# accept side of triangle and check the triangle is equilateral,isoceles or scalenne

side1=int(input("Enter side of triangle:"))
side2=int(input("Enter side of triangle:"))
side3=int(input("Enter side of triangle:"))

if(side1==side2 and side2==side3 and side1== side3):
    print("this triangle is equilateral trinangle!!")
elif(side1==side2 or side2==side3 or side1== side3):
    print("this triangle is isoceles trinangle!!")
else:
    print("this triangle is scalenne trinangle!!")