taskNum = int(input("Enter the number of tasks you want to create: "))

todoList = []

for i in range(taskNum):
    task = input(f"Enter task {i + 1}: ")
    todoList.append(task)

print(todoList)
