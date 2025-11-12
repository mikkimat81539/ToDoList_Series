# Create a To Do List where I can add more tasks after inputting first tasks

todoList = []

def createTask():
    taskNum = int(input("Enter the number of tasks you want: "))
    
    for i in range(taskNum):
        task = input(f"Enter task {i + 1}: ")
        todoList.append(task)

createTask()

userInput = input("Do you want to add more tasks, YES or NO: ").upper()

if userInput == "YES":
    createTask()
    print(todoList)

elif userInput == "NO":
    print(todoList)

else:
    print("invalid response")

