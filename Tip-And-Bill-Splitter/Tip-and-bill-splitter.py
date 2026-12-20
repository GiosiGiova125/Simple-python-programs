print ("Insert the ammount that you need to split")
total= int (input(""))

print ("How much tip do you want to leave?")
tip= int (input(""))

print ("How much peaple are there?")
people=int (input(""))

calc_tip=total+tip
print ("Total ammount:", calc_tip)
tot= round (calc_tip/people,2)
print ("One person should pay", tot)