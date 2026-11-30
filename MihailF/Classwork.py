def task_1():
    """Задача 1. Вычисление по формуле"""
    height = float(input("Рост (см): "))
    weight = height - 110
    print(f"{weight:.1f} кг")


def task_2():
    """Задача 2. Конвертер температуры"""
    c = float(input("Температура (°C): "))
    f = c * 9 / 5 + 32
    k = c + 273.15
    print(f"{f:.1f} °F, {k:.2f} K")


def task_3():
    """Задача 3. Счёт за покупку"""
    price = float(input("Цена: "))
    qty = int(input("Количество: "))
    total = price * qty
    if total > 1000:
        total *= 0.9
    print(f"{total:.1f}")


def task_4():
    """Задача 4. Разделение числа"""
    n = int(input("Число (100..999): "))
    digit_sum = (n // 100) + (n // 10 % 10) + (n % 10)
    print(digit_sum)


def task_5():
    """Задача 5. Чётное или нечётное"""
    n = int(input("Число: "))
    print("чётное" if n % 2 == 0 else "нечётное")


def task_6():
    """Задача 6. Високосный год"""
    year = int(input("Год: "))
    is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    print("високосный" if is_leap else "не високосный")


def task_7():
    """Задача 7. Максимум и минимум из трёх"""
    a = float(input("Число 1: "))
    b = float(input("Число 2: "))
    c = float(input("Число 3: "))

    mx = a
    if b > mx:
        mx = b
    if c > mx:
        mx = c

    mn = a
    if b < mn:
        mn = b
    if c < mn:
        mn = c

    print(f"макс: {mx}, мин: {mn}")


def task_8():
    """Задача 8. Надёжный пароль"""
    pwd = input("Пароль: ")
    has_len = len(pwd) >= 8
    has_digit = any(ch.isdigit() for ch in pwd)
    has_upper = any(ch.isupper() for ch in pwd)

    print("надёжный" if (has_len and has_digit and has_upper) else "ненадёжный")


def task_9():
    """Задача 9. Сумма диапазона"""
    a = int(input("A: "))
    b = int(input("B: "))
    start, end = min(a, b), max(a, b)
    print(sum(range(start, end + 1)))


def task_10():
    """Задача 10. Таблица умножения"""
    n = int(input("N: "))
    for k in range(1, 11):
        print(f"{n} x {k} = {n * k}")


def task_11():
    """Задача 11. Подсчёт гласных"""
    text = input("Строка: ").lower()
    vowels = set("aeiou")
    print(sum(1 for ch in text if ch in vowels))


def task_12():
    """Задача 12. Обратный порядок слов"""
    words = input("Предложение: ").split()
    print(" ".join(reversed(words)))


def task_13():
    """Задача 13. Второй по величине"""
    nums = list(map(int, input("Числа: ").split()))
    unique_sorted = sorted(set(nums), reverse=True)
    print(unique_sorted[1])


def task_14():
    """Задача 14. Удаление дубликатов"""
    words = input("Строка: ").split()
    seen = set()
    unique = []
    for w in words:
        if w not in seen:
            seen.add(w)
            unique.append(w)
    print(" ".join(unique))


def task_15():
    """Задача 15. Ступенчатый треугольник"""
    n = int(input("N: "))
    for i in range(1, n + 1):
        print("*" * i)


TASKS = {
    1: task_1,
    2: task_2,
    3: task_3,
    4: task_4,
    5: task_5,
    6: task_6,
    7: task_7,
    8: task_8,
    9: task_9,
    10: task_10,
    11: task_11,
    12: task_12,
    13: task_13,
    14: task_14,
    15: task_15,
}


def run_task(number):
    task = TASKS[number]
    print(f"\n=== {task.__doc__} ===")
    task()


def run_all():
    for number in TASKS:
        run_task(number)


def menu():
    while True:
        print("\nСписок задач:")
        for task in TASKS.values():
            print(f"  {task.__doc__}")
        print("  all - выполнить все задачи")
        print("  0 - выход")

        choice = input("Номер задачи: ").strip().lower()

        if choice == "0":
            break
        elif choice == "all":
            run_all()
        elif choice.isdigit() and int(choice) in TASKS:
            run_task(int(choice))
        else:
            print("Нет такой задачи, попробуйте ещё раз.")


if __name__ == "__main__":
    menu()
