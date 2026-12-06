import os
import time
import psutil
from datetime import datetime 

while True :
    os.system("cls")
    
    print("=" * 35)
    print("          SYSTEM MONITOR")
    print("=" * 35)
    
    print(f"\nCPU Usage                             :{psutil.cpu_percent()}%")    
    print(f"RAM Usage                               :{psutil.virtual_memory().percent}%")
    print(f"DISK Usage                              :{psutil.disk_usage('/').percent}%") 
    
    battery = psutil.sensors_battery() 
      
    break

if battery :
    print(f"Battery                                 :{battery.percent}%")
    
    print(f"Time                                    :{datetime.now().strftime('%I:%M,%S,%p')}")     

    time.sleep(0)
    