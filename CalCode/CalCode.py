#Let's import the sqrt module from math to calc a sqare root
from math import sqrt
#Let's create a welcome message
welcome_message="""
Welcome to CalCode!

To calc a sum press 1;
To calc a subtraction press 2;
To calc a moltiplication press 3;
To calc a division press 4;
To calc an exponential calculation press 5;
To calc a square root press 6;
To turn off CalCode write "exit"
"""
#And print it
print (welcome_message)

#Let's create a loop so the calculator will continue working until the iser stops it
while True:
    calc=input("Mode: ").lower()

    #I will add try so, after, i will add except to avoid crashing the program if there are some errors
    try:
        if calc=="1":
            #Let's use float so we can input eanven decimal numbers
            a=float(input("Write here the first number: "))
            b=float(input("Write here the second number: "))
            result=(a+b)
            print ("The result is: ", result)

        #And do the same thing with the others
        elif calc=="2":
            a=float(input("Write here the first number: "))
            b=float(input("Write here the second number: "))
            result=(a-b)
            print ("The result is: ", result)

        elif calc=="3":
            a=float(input("Write here the first number: "))
            b=float(input("Write here the second number: "))
            result=(a*b)
            print ("The result is: ", result)

        elif calc=="4":
            a=float(input("Write here the first number: "))
            b=float(input("Write here the second number: "))
            result=(a/b)
            print ("The result is: ", result)

        elif calc=="5":
            a=float(input("Write here the base: "))
            b=float(input("Write here the exponent: "))
            result=(a**b)
            print ("The result is: ", result)

        elif calc=="6":
            a=float(input("Write here the number: "))
            sq= sqrt (a)
            print ("Result: ", sq)

        #This is what happens if the user says exit
        elif calc == "exit":
            print ("Bye!")
            break

        else:
            print ("Command not found")

    except ValueError:
        print ("Write a valid number (no letters)")
    except ZeroDivisionError:
        print ("Can't devide for 0")
    except OverflowError:
        print ("The number is too big!")