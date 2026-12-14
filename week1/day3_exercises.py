cities = ["Dnipro", "Kyiv", "Odesa", "Lviv", "London"]
cities.append("Kherson")
cities.remove("Kiev")

print(cities[0])
print(cities[-1])
new = sorted(cities)
print(new)

massage = input("Please enter text: ")
letter = massage.split()

counts = {}
for word in letter:
    word = word.lower()
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

print(counts)

my_skills = {"php", "js", "git", "js", "html", "css", "woocommerce", "SQL", "RESTAPI"}
vacancy = {"python", "django", "git", "docker", "SQL", "RESTAPI"}

print(f"What I Can Do Already: {my_skills & vacancy}")
print(f"What You Need to Learn: {vacancy - my_skills}")

products = [("Laptop", 35000), ("Mouse", 800), ("Monitor", 12000)]

max_name = ""
max_price = 0
for name, price in products:
    if price > max_price:
        max_name = name
        max_price = price

print(f"Most expensive: {max_name} ({max_price} UAH)")

prices = {"apple": 30, "banana": 45, "orange": 60}

product = input("Enter product name: ").strip().lower()
print(prices.get(product, "Not found"))

total_cost = 0
for price in prices.values():
    total_cost += price

print(f"Total cost: {total_cost} UAH")