# BMI (Body Mass Index)

weight = float(input("ENTER WEIGHT IN (kg) :"))
height = float(input("ENTER HEIGHT IN (m) :"))

bmi = weight / (height ** 2)

print("\nYour Bmi is : " , round(bmi,2))

if bmi < 18.5 :
    print("Underweight....")
    
elif bmi < 25 :
    print("Normal weight....")
    
else :
    print("Overweight....")
    
        