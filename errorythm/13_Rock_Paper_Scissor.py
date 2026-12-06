import random 
items = ["rock" , "paper" , "scissor"]

computer = random.choice(items)

user = input("Rock Paper or Scisoor :").lower()

print("COMPUTER CHOOSES",computer)

if user == computer :
    print("Match Draw.........!")
    
elif user == "rock" and computer == "scissor" :
    print("User Winnnn!!!!!!!")
    
elif user == "paper" and computer == "rock" :
    print("User Winnnn!!!!!!!")
       
elif user == "scissor" and computer == "paper" :
    print("User Winnnn!!!!!!!")

else :
    print("Computer Win ####")
 