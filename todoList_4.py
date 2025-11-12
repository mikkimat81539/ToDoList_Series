# create multiple to do list files

todoList = []

def createTask():
    taskNum = int(input("Enter the number of tasks you want to create: "))
    for i in range(taskNum):
        task = input(f"Enter task {i + 1}: ")
        todoList.append(task)

def createFile():
    nameFile = input("\nEnter the name of your file: ")

    joining = " \n".join(todoList)

    with open(f"tasks/{nameFile}.txt", "w") as file:
        file.write(joining)

while True:
    userInput = input("Do you want to create a new file YES or NO: ").upper()

    if userInput == "YES":
        createTask()
        createFile()
        todoList.clear()

    elif userInput == "NO":
        break

    else:
        print("Invalid Response. Input YES or NO")

