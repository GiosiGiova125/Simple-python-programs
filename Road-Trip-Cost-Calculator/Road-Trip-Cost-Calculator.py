print ("How many Km do you need to do?")
km=int(input(""))
print("How many Km/l does your car do in avrage")
kml=float(input(""))
print("How much does gas cost?")
gas_cost=float(input(""))

necessary_gas=km/kml
gas=gas_cost*necessary_gas

print ("Will you use the highway?")
highway_use=input("").lower()
if highway_use==("yes"):
    print ("How many toll booths are there?")
    toll=int (input(""))
    print ("How much does the toll cost?")
    toll_cost_input=float(input(""))
    toll_cost=toll*toll_cost_input
    print("So, the total to pay for tolls is:", toll_cost)
    print ("How many people are in the car?")
    people_toll=int (input(""))
    gas_each_person_toll = round((gas + toll_cost) / people_toll, 2)
    print ("The total is", gas_each_person_toll, "each")
    

else:
    print("How many people are in the car?")
    people_no_toll=int (input(""))
    gas_each_person_no_toll=round(gas/people_no_toll,2)
    print ("The total is", gas_each_person_no_toll, "each")
