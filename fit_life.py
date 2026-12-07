# Проект FitLife - MVP версия 1.0

# Константы
WATER_PER_KG = 30
ML_PER_LITER = 1000

# Сбор информации
print('Привет, давай познакомимся!')
user_name = input('Как тебя зовут?\n').title()
user_age = int(input('Какой у тебя возраст?\n'))
user_weight = float(input('Какой у тебя вес в кг?\n'))
user_height = float(input('Какой у тебя рост в метрах (например 1.75)?\n'))

# Расчёты
bmi = round(user_weight / user_height ** 2, 1)
water_needed = user_weight * WATER_PER_KG / ML_PER_LITER

# Результат
print(f'Привет, {user_name}!')
print()
print('Твой результат:')
print(f'Возраст {user_age} лет')
print(f'Индекс массы тела: {bmi}')
print(f'Норма воды: {water_needed} л. в день')
print()
print('Расчет окончен. Будь здоров!')
