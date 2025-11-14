def text_to_number(text):
    # Словари для преобразования текста в числа
    units = {
        'ноль': 0, 'один': 1, 'два': 2, 'три': 3, 'четыре': 4, 'пять': 5,
        'шесть': 6, 'семь': 7, 'восемь': 8, 'девять': 9
    }
    
    teens = {
        'десять': 10, 'одиннадцать': 11, 'двенадцать': 12, 'тринадцать': 13,
        'четырнадцать': 14, 'пятнадцать': 15, 'шестнадцать': 16,
        'семнадцать': 17, 'восемнадцать': 18, 'девятнадцать': 19
    }
    
    tens = {
        'двадцать': 20, 'тридцать': 30, 'сорок': 40, 'пятьдесят': 50,
        'шестьдесят': 60, 'семьдесят': 70, 'восемьдесят': 80, 'девяносто': 90
    }
    
    # Обработка отрицательных чисел
    is_negative = False
    if text.startswith('минус'):
        is_negative = True
        text = text[6:]  # Убираем "минус "
    
    # Обработка десятичных дробей
    if 'целая' in text:
        parts = text.split('целая')
        integer_part = parts[0].strip()
        fractional_part = parts[1].strip()
        
        # Преобразуем целую часть
        integer_num = 0
        if integer_part:
            words = integer_part.split()
            for word in words:
                if word in tens:
                    integer_num += tens[word]
                elif word in units:
                    integer_num += units[word]
                elif word in teens:
                    integer_num += teens[word]
        
        # Преобразуем дробную часть
        fractional_num = 0
        if fractional_part:
            frac_words = fractional_part.split()
            for word in frac_words:
                if word in units:
                    fractional_num = fractional_num * 10 + units[word]
        
        # Собираем число
        result = integer_num + fractional_num / (10 ** len(fractional_part.split()))
        return -result if is_negative else result
    
    # Преобразование целых чисел
    words = text.split()
    result = 0
    temp = 0
    
    for word in words:
        if word in tens:
            temp += tens[word]
        elif word in teens:
            temp += teens[word]
        elif word in units:
            temp += units[word]
    
    result = temp
    return -result if is_negative else result

def number_to_text(number):
    # Словари для преобразования чисел в текст
    units = {
        0: 'ноль', 1: 'один', 2: 'два', 3: 'три', 4: 'четыре', 5: 'пять',
        6: 'шесть', 7: 'семь', 8: 'восемь', 9: 'девять'
    }
    
    teens = {
        10: 'десять', 11: 'одиннадцать', 12: 'двенадцать', 13: 'тринадцать',
        14: 'четырнадцать', 15: 'пятнадцать', 16: 'шестнадцать',
        17: 'семнадцать', 18: 'восемнадцать', 19: 'девятнадцать'
    }
    
    tens = {
        20: 'двадцать', 30: 'тридцать', 40: 'сорок', 50: 'пятьдесят',
        60: 'шестьдесят', 70: 'семьдесят', 80: 'восемьдесят', 90: 'девяносто'
    }
    
    # Обработка отрицательных чисел
    if number < 0:
        return 'минус ' + number_to_text(-number)
    
    # Обработка дробных чисел
    if isinstance(number, float) and not number.is_integer():
        integer_part = int(number)
        fractional_part = round(number - integer_part, 6)  # Округляем до миллионных
        
        # Преобразуем дробную часть в текст
        fractional_text = ''
        frac_str = str(fractional_part).split('.')[1]
        for digit in frac_str:
            if digit != '0':  # Пропускаем нули в конце
                fractional_text += units[int(digit)] + ' '
        
        integer_text = number_to_text(integer_part)
        return f'{integer_text} целая {fractional_text.strip()}'
    
    # Преобразование целых чисел
    if number < 10:
        return units[number]
    elif 10 <= number < 20:
        return teens[number]
    elif 20 <= number < 100:
        tens_digit = (number // 10) * 10
        units_digit = number % 10
        if units_digit == 0:
            return tens[tens_digit]
        else:
            return f'{tens[tens_digit]} {units[units_digit]}'
    else:
        return str(number)  # Для чисел >= 100

def find_period(numerator, denominator):
    """Находит период десятичной дроби"""
    remainder = numerator % denominator
    seen = {}
    decimal_part = ""
    position = 0
    
    while remainder != 0 and remainder not in seen:
        seen[remainder] = position
        remainder *= 10
        decimal_digit = remainder // denominator
        decimal_part += str(decimal_digit)
        remainder = remainder % denominator
        position += 1
        
        if position > 4:  # Ограничиваем поиск периода
            break
    
    if remainder == 0:
        return decimal_part, None
    else:
        start = seen[remainder]
        period = decimal_part[start:]
        return decimal_part[:start], period

def calculate_expression(expression):
    # Разбиваем выражение на части
    parts = expression.split()
    
    if len(parts) < 3:
        return "Ошибка: неверный формат выражения"
    
    # Извлекаем числа и операцию
    num1_text = parts[0]
    operation = parts[1]
    num2_text = ' '.join(parts[2:])
    
    # Преобразуем текстовые представления в числа
    try:
        num1 = text_to_number(num1_text)
        num2 = text_to_number(num2_text)
    except:
        return "Ошибка: неверный формат чисел"
    
    # Выполняем операцию
    try:
        if operation == 'плюс':
            result = num1 + num2
        elif operation == 'минус':
            result = num1 - num2
        elif operation == 'умножить':
            result = num1 * num2
        elif operation == 'разделить':
            if num2 == 0:
                return "Ошибка: деление на ноль"
            result = num1 / num2
        elif operation == 'остаток':
            if num2 == 0:
                return "Ошибка: деление на ноль"
            result = num1 % num2
        else:
            return "Ошибка: неизвестная операция"
    except:
        return "Ошибка при вычислении"
    
    # Обработка периодических дробей для операции деления
    if operation == 'разделить' and isinstance(result, float):
        # Проверяем, является ли дробь периодической
        integer_part = int(result)
        fractional = abs(result - integer_part)
        
        if fractional > 0:
            # Ищем период
            numerator = abs(int(num1 * 1000000))  # Умножаем для точности
            denominator = abs(int(num2 * 1000000))
            non_periodic, period = find_period(numerator, denominator)
            
            if period and len(period) <= 4:
                # Формируем представление с периодом
                if integer_part == 0 and result < 0:
                    integer_part = -0
                sign = '-' if result < 0 else ''
                if non_periodic:
                    return f"{sign}{abs(integer_part)}.({non_periodic})({period})"
                else:
                    return f"{sign}{abs(integer_part)}.({period})"
    
    # Преобразуем результат обратно в текст
    return number_to_text(result)

# Основная программа с вводом от пользователя
print("Калькулятор для текстовых выражений")
print("Доступные операции: плюс, минус, умножить, разделить, остаток")
print("Примеры ввода:")
print("  двадцать пять плюс тридцать семь")
print("  десять разделить три")
print("  минус пять умножить два")
print("  два целая пять разделить два")
print("Для выхода введите 'выход'")
print("-" * 50)

while True:
    user_input = input("\nВведите выражение: ").strip().lower()
    
    if user_input == 'выход':
        print("До свидания!")
        break
    
    if not user_input:
        continue
    
    result = calculate_expression(user_input)
    print(f"Результат: {result}")