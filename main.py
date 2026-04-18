def show():
    with open("todo.txt", "r") as f:
        print(f.read())

def add(task):
    with open("todo.txt", "a") as f:
        f.write(task + "\n")

def delete(task):
    with open("todo.txt", "r") as f:
        tasks = f.readlines()
    with open("todo.txt", "w") as f:
        for t in tasks:
            if t.strip() != task:
                f.write(t)

while True:
    cmd = input("add/show/delete/exit: ")
    if cmd == "add":
        add(input("Task: "))
    elif cmd == "show":
        show()
    elif cmd == "delete":
        delete(input("Task: "))
    elif cmd == "exit":
        break
