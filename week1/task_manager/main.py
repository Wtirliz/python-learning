title = input("Name task: ").strip().capitalize()
priority = int(input("Priority enter a number from 1 to 3: "))
while priority < 1 or priority > 3:
    print("Error: enter a number from 1 to 3")
    priority = int(input("Priority (1-3): "))
hours = float(input("How many hours: "))

print("=== Task ===")
print(f"Title:     {title}")
print(f"Priority:  {priority}")
print(f"Hours:     {hours:.1f} ({int(hours * 60)} min)")
