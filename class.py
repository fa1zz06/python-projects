import os
from colorama import Fore, Style, init
init()
def clear_screen():
    os.system("cls" if os.name=="nt" else "clear")
tasks=[]
def get_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass
    except FileNotFoundError:
        pass
def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")
print(Fore.CYAN+"------welcome to To do List amde by Faiz------"+Style.RESET_ALL)
print(Fore.GREEN+"\n1. Task:what to do?: ")
print("2. Make changes in task: ")
print("3. Delete task: ")
print("4. View all tasks: ")
print("5. Exit")

def show_menu():
    
    while True:
        clear_screen()
        
       
        
        option=input(Fore.YELLOW+"Enter number for selection: "+Style.RESET_ALL)
        if option=="1":
            task=input(Fore.RED+"Enter your task"+Style.RESET_ALL)
            tasks.append(task)
            save_tasks()
            print(Style.BRIGHT+Fore.MAGENTA+"task added!!"+Style.RESET_ALL)
        elif option=="2":
            if tasks:
                for index, task in enumerate(tasks):
                    print(f"{index+1}.{task}")
                try:
                        task_number=int(input("Enter task index: "))-1
                        
                        
                        if 0<=task_number<len(tasks):
                            new_task=input("Enter the new task: ")
                            tasks[task_number]=new_task
                            save_tasks()
                            print("Task edited succesfully" )
                        elif input ("wants to leave? y/n").lower()=="y":
                            print("Exiting edit mode.")
                    
                        else:
                            print("Invalid index")
                except ValueError:
                        print("index exited")

            else:
                print("No task to edit.")
        elif option=="3":
            if tasks:
                for index,task in enumerate(tasks):
                    print(f"{index+1}.{task}")
                try:
                    task_number=int(input("Enter task index to Delete."))-1
                    if 0<=task_number<len(tasks):
                        tasks.pop(task_number)
                        save_tasks()
                        print("Task deleted succesfully!")
                    else:
                        print("ivalid number")
                except ValueError:
                    print("Please enter a valid number")
            else:
                print("No task is available to delete.")
        elif option=="4":
            if tasks:
                print("your tasks: ")
                for index, task in enumerate(tasks):
                    print(f"{index+1}.{task}")
            else:
                print("No task to display.")
        elif option=="5":
            print("exitinf the to do list")
            break
        

        else:
            print("Invalid choice Eneter a valid a number")
if __name__ == "__main__":
    get_tasks()
    show_menu()








