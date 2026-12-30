from math import sqrt
welcome_message="""
Welcome to CalCode!

To calc a sum press 1;
To calc a subtraction press 2;
To calc a moltiplication press 3;
To calc a division press 4;
To calc an exponential calculation press 5;
To turn off CalCode write "exit"
"""
print (welcome_message)

while True:
    calc=input("Mode: ").lower()

    if calc == "1":
        a=float(input("Write here the first number: "))
        b=float(input("Write here the second number: "))
        result=(a+b)
        print ("The result is: ", result)

    elif calc =="2":
        a=float(input("Write here the first number: "))
        b=float(input("Write here the second number: "))
        result=(a-b)
        print ("The result is: ", result)

    elif calc =="3":
        a=float(input("Write here the first number: "))
        b=float(input("Write here the second number: "))
        result=(a*b)
        print ("The result is: ", result)

    elif calc =="4":
        a=float(input("Write here the first number: "))
        b=float(input("Write here the second number: "))
        result=(a/b)
        print ("The result is: ", result)

    elif calc =="5":
        a=float(input("Write here the base: "))
        b=float(input("Write here the exponent: "))
        result=(a**b)
        print ("The result is: ", result)

    elif calc == "exit":
        print ("Bye!")
        break
