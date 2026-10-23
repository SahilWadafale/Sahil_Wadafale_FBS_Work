
units = int(input("Enter electricity unit charges "))
total_bill_price = 0
bill = 0
if(units < 50):
    bill = units * 0.50
elif(units < 150):
    bill = (units * 0.50) + ((units-50)*0.75)
elif(units < 250):
    bill = (50 * 0.50) + (100 * 0.75) + ((units-150)*1.20)
else:
    bill = (50 * 0.50) + (100 * 0.75) + (100 * 1.20) + ((units-250)*1.50)

surcharge = bill * 0.20
total_bill_price = surcharge + bill

print("bill :",bill)
print("surcharge :",surcharge)
print("total_bill_price :",total_bill_price)