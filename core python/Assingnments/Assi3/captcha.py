# Write a program to prompt user to enter userid and password. After verifying
# userid and password display a 4 digit random number and ask user to enter the
# same. If user enters the same number then show him success message otherwise
# failed. (Something like captcha)

userid = input("Enter user ID::")
password = input("Enter user password::")

if(userid == "sahil" and password == "pass"):
    randomno = "35464"
    print(randomno)
    captcha = input("Enter captcha::")

    if(randomno == captcha):
        print("Success!!!")
    else:
        print("Not Success!!!")
else:
    print("Enter correct userid or password!!!")

