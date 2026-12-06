import random
import time
import os

horses = ["🐎" , "🐴" , "🦄"]
distance = [0,0,0]

choice = int(input("Choose Your Horse(1-3) : "))

while max(distance) < 30 :
    os.system("cls")
    
    for i in range(3):
        distance[i] += random.randint(0,2)
        print(" " * distance[i] + horses[i])
        
    time.sleep(0.2)
    
winner = distance.index(max(distance)) + 1

print(f"\n🏆 Horse {winner} won!")


if choice == winner :
    print(" 🎉 You won!!")
    
else :
    print("👎 You Lost")