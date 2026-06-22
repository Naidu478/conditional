n=int(input("enter a first number"))
b=int(input("enter a second number"))
print("1.addotion")
print("2.subtraction")
print("3.multiplication")
print("4.division")
a=int(input("enter 1 optin"))
if a==1:
    print(n+b,"addition of" ,n ,"and",b)
elif a==2:
    print(n-b,"subtractin of",n ,"and", b)
elif a==3:
    print(n*b,"multiplication of",n ,"and",b)

elif a==4:
    print(n/b,"division of of", n ,"and", b)

else:
    print("enter a number 1 to 4")


