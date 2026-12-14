while True:
    print()
    print("=== Task Manager ===")
    print("1 - Create task")
    print("2 - Calculate total time")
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
            if priority == 1:
                priority_text = "High"
            elif priority == 2:
                priority_text = "Medium"
            else:
                priority_text = "Low"
            hours = float(input("How many hours: "))
            if hours > 8:
                print("⚠ Consider splitting this task.")
            print("=== Task ===")
            print(f"Title:     {title}")
            print(f"Priority:  {priority_text}")
            print(f"Hours:     {hours:.1f} ({int(hours * 60)} min)")
        case "2":
            n = int(input("How many tasks: "))
            while n <= 0:
                print("Enter a number greater than 0")
                n = int(input("How many tasks: "))
            total = 0
            average= 0
            for i in range(n):
                hours = float(input(f"Hours for task {i + 1}: "))
                total += hours
            average = total/n
            print(f"Total:     {total:.1f} ({int(total * 60)} min)")
            print(f"Average:     {average:.1f} ({int(average * 60)} min)")
        case "0":
            print("Goodbye")
            break
        case _:
            print("Unknown option")
