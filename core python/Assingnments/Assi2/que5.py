# calculate selling prize

c_prize = float(input("Enter cost prize:"))
disc = float(input("Enter discount:"))

disc_amount = c_prize * disc/100

sell_price = c_prize - disc_amount

print("Selling price of product is",sell_price)
