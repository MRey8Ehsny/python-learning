#1-add 
#2-view
#3-remove 
#4-exit

#emty list out loop for not remove
tasks = []

while True :
    print("1: Add | 2: Show | 3: remove | 4: Exit")
    choice = input ("Enter your choice: ").strip()
    if choice == "1" :
        task = input ("Enter your new task: ").strip()
        if task != "" :
            tasks.append(task)
            print("your task added")   
        else:
            print("Task cannot be emty.")
    elif choice == "2" :
        if len(tasks) == 0 :
            print("No added task yet")
        else:
            for index in range(len(tasks)):
                print(index + 1, "-" , tasks[index])
    elif choice == "3" :
        number = input("Enter task number to remove: ").strip()
        #isdecimal-0-9 not str float negetive
        if number.isascii() and number.isdecimal() :
            #convert in from str number --->-1 for start 0 index
            index = int (number) -1
            if 0 <= index < len(tasks) :
                remove_task = tasks.pop(index)
                print("Removed: ", remove_task)
            else:
                print("Number ia out of range")
        else:
            print("digits 0-9")
    elif choice == "4" :
        break
    else:
        print("invalid choice")
print("GoddBye")