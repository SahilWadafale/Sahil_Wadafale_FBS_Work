# find roots of quadractic equation

print("quadractic eqn is like- aX^2 + bx + c ")

# take a inputs
a = int(input("Enter a:"))
b = int(input("Enter b:"))
c = int(input("Enter c:"))

# finds roots
d = (b*b)- (4 * a * c)     # discriminant
x1= (-b+(d**0.5))/(2*a)
x2= (-b-(d**0.5))/(2*a)

# show results
print("roots of quad equation are",x1,"OR",x2)
