import random
#Welcome messages
print ("Welcome to rock paper and scissors!")
print ("To play simply write your answare here:")
#computer and user choice variables
computer_choice=random.choice (["rock", "paper", "scissors"])
user_choice=input ("")

print (computer_choice)

if user_choice == computer_choice:
    print ("Tie")
#Note, when you insert if one time, the following commands need to have elif, so the else at the end can reed them all.
if user_choice=="paper" and computer_choice == "rock":
    print ("User wins")
elif user_choice=="rock" and computer_choice=="scissors":
    print ("User wins")
elif user_choice==("scissors") and computer_choice=="paper":
    print ("User wins")
else:
    print ("Pc wins")

