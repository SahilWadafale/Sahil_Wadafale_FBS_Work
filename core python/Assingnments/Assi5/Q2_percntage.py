numstd = int(input("Enter number of students: "))
n=1
tavgs=0
while(n<=numstd):
    s1=int(input("Enter mark of subject1: "))
    s2=int(input("Enter mark of subject2: "))
    s3=int(input("Enter mark of subject3: "))
    s4=int(input("Enter mark of subject4: "))
    s5=int(input("Enter mark of subject5: "))
    tsm = s1+s2+s3+s4+s5
    avgs = tsm/5
    print("Average of subjects marks of student" , n," = ",avgs)

    tavgs += avgs/numstd
    n+=1
print("Total average of all students",numstd,"  =",tavgs)