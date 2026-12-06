tasks = []

while True :
    print("\n🌹MY To - Do List🌹")
    print("1 - Add Task")
    print("2 - View Tasks")
    print("3 - Remove Task")
    print("4 - Exit")
    
    choice = input("Choose:")
    
    if choice == "1" :
        task = input("🤍Enter Task : ")
        tasks.append(task)
        print("Task Added")
        
    elif choice == "2" :
        print("\nYour Tasks :")
        
        if len(tasks) == 0 :
            print("❌No Tasks Found")
        else :
            for i, task in enumerate(tasks,start=1) :
                print(f"{i}. {task}")
                
    elif choice == "3" :
        task = input("👍Enter Task To Remove : ")
        
        if task in tasks :
            tasks.remove(task)
            print("Task Removed✅")
        else :
            print("Task Not Found")
            
    elif choice == "4" :
        print("Bye....💜✨") 
        break 
    
    else :
        print("Invalid Choice")   