# accept price from user ask the user if student and purchase more than 500 then discount is 20% otherwise 10% but he is not std then if he purchased more than 600 discount is 15 otherwise is not discount


price =  float(input("Enter price of product::"))
std = input("Are you std?(y/n)")

if(std == 'y'):
    if(price>500):
        dis = price * 0.20
        totol = price - dis
        print("Total price is",totol)
    else:
        dis = price * 0.10
        totol = price - dis
        print("Total price is",totol)
else:
    if(price>600):
        dis = price * 0.15
        totol = price - dis
        print("Total price is",totol)
    else:
        print("you are not get any discount!!")