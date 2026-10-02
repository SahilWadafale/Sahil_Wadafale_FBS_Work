# Accept no. of passengers from user and per ticket cost. Then accept age of each
# passenger and then calculate total amount to ticket to travel for all of them based on
# following condition :
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.


no_passenger = int(input("Enter number of passenger:: "))
ticket_cost = int(input("Enter passenger ticket cost:: "))
total_amount = 0
ticket_discount = 0
for i in range(no_passenger):
    age_passenger = int(input("Enter number of passenger age:: "))
    if(age_passenger<12):
        ticket_discount = ticket_cost * 0.30
        ticket_amount = ticket_cost - ticket_discount
        total_amount += ticket_amount
    elif(age_passenger>59):
        ticket_discount = ticket_cost * 0.50
        ticket_amount = ticket_cost - ticket_discount
        total_amount += ticket_amount
    else:
        total_amount += ticket_cost

print("Total amount to ticket to travel for all::",total_amount)