tasks = []
PRIORITY_LABELS = {1: "High", 2: "Medium", 3: "Low"}
while True:
    print()
    print("=== Task Manager ===")
    print("1 - Add task")
    print("2 - Show tasks")
    print("3 - Mark task as done")
    print("4 - Delete task")
    print("5 - Statistics")
    print("0 - Exit")
    command = input("Select option: ")

    match command:
        case "1":
            while True:
                title = input("Name task: ").strip().capitalize()
                if not title:
                    print("Please enter name task")
                else:
                    break
            priority = int(input("Priority (1-3): "))
            while priority < 1 or priority > 3:
                print("Error: enter a number from 1 to 3")
                priority = int(input("Priority (1-3): "))
            hours = float(input("How many hours: "))
            if hours > 8:
                print("⚠ Consider splitting this task.")
            task = {
                "title": title,
                "priority": priority,
                "hours": hours,
                "done": False,
            }
            tasks.append(task)
            print(f"Task '{title}' added")
        case "2":
            if not tasks:
                print("No tasks yet")
            for i, task in enumerate(tasks, start=1):
                status = "x" if task["done"] else " "
                print(
                    f"{i}. [{status}] {task['title']} | {PRIORITY_LABELS[task['priority']]} | {task['hours']:.1f} h"
                )
        case "3":
            number = int(input("Task number to mark as done: "))
            if 1 <= number <= len(tasks):
                task = tasks[number - 1]
                task["done"] = True
                print(f"Task '{task['title']}' marked as done")
            else:
                print("Task not found")
        case "4":
            number_del = int(input("Task number to delete: "))
            if 1 <= number_del <= len(tasks):
                task = tasks.pop(number_del - 1)
                print(f"Task '{task['title']}' deleted")
            else:
                print("Task not found")
        case "5":
            if not tasks:
                print("No tasks yet")
                continue
            total_hours = 0
            total_done = 0
            for task in tasks:
                total_hours += task["hours"]
                if task["done"]:
                    total_done += 1
            print("Statistics")
            print(f"Count tasks: {len(tasks)}")
            print(f"Total done tasks: {total_done}")
            print(f"Total hours tasks: {total_hours:.1f} h")
            print(f"Average hours tasks: {total_hours / len(tasks):.1f} h")
        case "0":
            print("Goodbye")
            break
        case _:
            print("Unknown option")
