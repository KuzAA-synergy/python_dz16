# 03 Список уникальных цифр числа

num = int(input("Введите число: "))
unique_digits = sorted(set(str(num)), key=int)
print(unique_digits)