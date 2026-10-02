# calculate salary

basic_sal = float(input("Enter basic salary:"))

da = basic_sal * 10/100
ta = basic_sal * 12/100
hra = basic_sal * 15/100

total_sal = basic_sal + da + ta + hra

print("Total salary is",total_sal)