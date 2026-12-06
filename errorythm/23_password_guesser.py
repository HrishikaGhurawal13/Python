import time
import random

chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

password = input("Set Password :")

print("\nACcessing Database..................")

guess = ""

while guess != password :
    guess = ""
    
    for i in range(len(password)) :
        guess += random.choice(chars)
        
    print("\n Trying......!",guess) 
    time.sleep(0.01)
       
print("\n✅ PASSWORD Cracked :", password)