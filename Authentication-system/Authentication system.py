print("Welcome to the authentication system, to get started create your username and password")
print("Enter a new username:")
username = input ()
print("Good, now enter a secure password")
password = input ()
print("Perfect, now that you have created your authentication details, whenever you want to enter the system just type autenticazione below")
attesa = input()
if attesa == ("autenticazione"):
    print("Operating system")
    print("Enter username")
    attesa_username = input ()
    if attesa_username == username:
        print("Enter password")
        attesa_password = input ()
        if attesa_password == password:
            print("Welcome")
        else:
            print("Wrong password")
    else:
        print("Wrong username")
        
else:
    print("Command not recognized")
