import time
print(""" 
      ╔══════════════════╗
      ║FINGERPRINT SCAN  ║
      ╚══════════════════╝""")

input("Place Finger And Press Enter....!")

steps = ["Scanning..!" ,
         "Reading Biometrics....!" ,
         "Matching Indentity" ,
         "Unlocking System"]

for step in steps :
    print(step)
    time.sleep(0.5)
    
    print("\nACCESS GRANTED ✅")