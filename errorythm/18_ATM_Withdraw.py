balance = 10000

amount = int(input("ENTER WITHDRAW AMOUNT : "))

if amount <= balance :
    balance -= amount 
    print("✅ Withdraw Sucessfull")
    print("Remaining Balance :" , balance)
    
else :
    print("Insufficient Amount..")    