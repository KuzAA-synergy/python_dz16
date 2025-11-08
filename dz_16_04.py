# 04 Самая популярная цифра

N = int(input("Введите количество чисел: "))

all_digits = ""
for _ in range(N):
    all_digits = all_digits.join(input())

digit_counts = {}
for digit in all_digits:
    digit_counts[int(digit)] = digit_counts.get(int(digit), 0) + 1

most_common_digit = max(digit_counts.items(), key=lambda x: (x[1], x[0]))[0]

print(most_common_digit)