name = "Тимур"
city = "Дніпро"
birth_year = 1989

print(f"Мене звати {name}, мені {2026 - birth_year} років. Я живу в місті {city}. ")

number_one = int(input("Введи перше число: "))
number_two = int(input("Введи друге число: "))

print(f"Сума: {number_one + number_two}")
print(f"Різниця: {number_one - number_two}")
print(f"Ділення: {number_one / number_two}")
print(f"Ділення цілочисельне: {number_one // number_two}")

price = float(input("Введи ціну: "))
dollar = float(input("Введи курс долара: "))

print(f"Ціна: {price:.2F} грн. В доларах {price / dollar:.2F}")

info = input("Please write custom text ")

print(
    f"Text: {info} Text Big: {info.upper()} Довжина: {len(info)} Перші 3 символи: {info[0:3]} "
)
