print ("write down here the location of the file that you wnat to commit")
location=input("")
print("Do you want to push only one file (1) or all the file in the directory (2)?")
files= input("")
if files=="1":
    print("Write down here the name of the file that you want to commit:")
    file_name= input("")

elif files=="2":
    file_name=" "+"."

print ("Write down here your commit")
commit=input ("").lower()
print ("Copy and paste this commands into the terminal:")
print ("cd", location)
print ("git add" + file_name)
print ('git commit -m "',commit,'"')
print ("git push")