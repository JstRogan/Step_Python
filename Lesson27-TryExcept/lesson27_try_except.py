name_input = input("Введите имя: ")
age_input = input("Введите возраст: ")

try:
    age_value = int(age_input)
    if age_value < 0 or age_value > 130:
        raise ValueError("Некорректный возраст")
    print(f"Привет, {name_input}! Твой возраст – {age_value}")
except ValueError:
    print("Ошибка: некорректный возраст")


def format_greeting(name, age):
    age_value = int(age)
    if age_value < 0 or age_value > 130:
        raise ValueError("Некорректный возраст")
    return f"Привет, {name}! Твой возраст – {age_value}"


def format_greeting_safe(name, age):
    try:
        return format_greeting(name, age)
    except ValueError:
        return "Ошибка: некорректный возраст"


print("Версия функции без обработки исключения внутри функции:")
try:
    print(format_greeting(name_input, age_input))
except ValueError:
    print("Ошибка: некорректный возраст")

print("Версия функции с обработкой исключения внутри функции:")
print(format_greeting_safe(name_input, age_input))
