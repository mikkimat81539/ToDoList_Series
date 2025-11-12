# Save creatd tasks in a file

todoList = []

def createTasks():
    taskNum = int(input("Enter the number of tasks you want to create: "))
    for i in range(taskNum):
        tasks = input(f"Input task {i + 1}: ")
        todoList.append(tasks)

createTasks()

joining = " \n".join(todoList)

# save to file
with open("tasks/todoList.txt", "w") as f:
    f.write(f"{joining}")