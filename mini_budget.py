expenses = []

while True:
    user_input = input('Введите расход (или "стоп"): ')
    if user_input == "стоп":
        break
    try:
        expense = int(user_input)
        expenses.append(expense)
    except ValueError:
        print('Ошибка: нужно число или "стоп".')

if len(expenses) == 0:
    print("Вы не ввели ни одной траты.")
else:
    total = sum(expenses)
    count = len(expenses)
    average = total / count
    print(f"Всего трат: {count}")
    print(f"Сумма: {total}")
    print(f"Средняя трата: {average:.2f}")
