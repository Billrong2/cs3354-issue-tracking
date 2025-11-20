TASKS_FILE = "data/tasks.txt"


def load_tasks():
    try:
        with open(TASKS_FILE, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        for t in tasks:
            f.write(t + "\n")


def add_task(description):
    tasks = load_tasks()
    tasks.append(description)
    save_tasks(tasks)


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet.")
    else:
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")


if __name__ == "__main__":
    import sys

    if sys.argv[1] == "list":
        list_tasks()
    elif sys.argv[1] == "add":
        description = " ".join(sys.argv[2:])
        add_task(description)
        print("Task added.")
    else:
        print("Unknown command:", sys.argv[1])

