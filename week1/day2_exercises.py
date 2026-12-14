import random
number = int(input("Please enter number: "))

if number < 0:
    label = "Number minus"
elif number > 0:
    label = "Number plus"
else:
    label = "Number zero"

print(label)


for count in range(1, 11):
    print(f"Table: 7 * {count} = {count * 7}")

total = 0
for i in range(1, 101):
    if i % 3 == 0 or i % 5 == 0:
        total += i
print(f"Summ: {total}")

text = input("Please enter text: ")
letters = 0
for letter in text.lower():
    if letter in "aeiou":
        letters += 1

print(f"Letters: {letters}")

secret = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Please enter number from 1 to 10: "))

    if guess < 1 or guess > 10:
        print("Error: enter a number from 1 to 10")
        continue    
    attempts += 1

    if guess < secret:
        print("Bigger!")
    elif guess > secret:
        print("Smaller!")
    else:
        print(f"Correct! Attempts: {attempts}")
        break
