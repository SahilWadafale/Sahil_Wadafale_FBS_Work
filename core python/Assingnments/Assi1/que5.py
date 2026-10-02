# calculate compound interest

# take a inputs
p=float(input("Enter principal/amount:"))
t=float(input("Enter time period (years):"))
# t1=float(input("Enter time period (months):"))
r=float(input("Enter rate of interest:"))

# calculate compound interest

amount = p * (1+(r/100))**t

CI = amount - p

# interest=(p*t1*r)/1200

# show result
print("compound interest is",CI)

