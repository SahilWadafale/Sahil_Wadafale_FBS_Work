# converte time hh,mm,ss into seconds

hh = int(input("Enter hh"))
mm = int(input("Enter mm"))
ss = int(input("Enter ss"))

tss = (hh * 60 * 60) + (mm * 60) + ss

print("total seconds => ",tss,"seconds")