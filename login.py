user_name='naidu'
password=12345
a=input("enter a user name")
b=int(input("enter a password"))
if user_name==a and password==b:
    print("login detail are correct")
elif user_name==a and password!=b:
    print("incorrect password")
elif user_name!=a and password==b:
    print("incorrect user name")
else:
    print("invalid details")
    