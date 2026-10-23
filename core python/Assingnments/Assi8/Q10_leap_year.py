# Write a program to check if entered year is a leap year or not.

def leapyear(year):
    if year%4 == 0 or year%400 == 0 or year%100 == 0:
        return "leap year"
    else:
        return "not leap year"

n = int(input("Enter the year: "))
res = leapyear(n)
print("given year is", res)