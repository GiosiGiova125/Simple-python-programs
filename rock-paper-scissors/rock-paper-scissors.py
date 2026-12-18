import random
#Welcome messages
print ("Welcome to rock paper and scissors!")
print ("To play simply write your answare here:")

#Pointage
Pc_points=0
User_points=0

while True:
    #computer and user choice variables
    computer_choice=random.choice (["rock", "paper", "scissors"])
    user_choice=input("").lower ()

    print (computer_choice)

    #Note, when you insert if one time, the following commands need to have elif, so the else at the end can reed them all.
    if user_choice=="paper" and computer_choice == "rock":
        print ("User wins")
        User_points+=1
        print ("User:",User_points)
        print ("Pc:", Pc_points)
    elif user_choice=="rock" and computer_choice=="scissors":
        print ("User wins")
        User_points+=1
        print ("User:",User_points)
        print ("Pc:", Pc_points)
    elif user_choice=="scissors" and computer_choice=="paper":
        print ("User wins")
        User_points+=1
        print ("User:",User_points)
        print ("Pc:", Pc_points)
    elif computer_choice=="rock" and user_choice == "scissors":
        print ("Pc wins")
        Pc_points+=1
        print ("User:", User_points)
        print ("Pc:", Pc_points)
    elif computer_choice=="paper" and user_choice == "rock":
        print ("Pc wins")
        Pc_points+=1
        print ("User:", User_points)
        print ("Pc:",Pc_points)
    elif computer_choice=="scissors" and user_choice == "paper":
        print ("Pc wins")
        Pc_points+=1
        print ("User:", User_points)
        print ("Pc:",Pc_points)
    elif user_choice==computer_choice:
        print ("Tie")
        print ("User:", User_points)
        print ("Pc:", Pc_points)
    elif user_choice=="exit":
        print ("Goodbye!")
        break
    else:
        print("Error! Write rock, paper o scissors.")