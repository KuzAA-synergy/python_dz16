# 02 Маркировка батончиков

N = int(input("Введите количество батончиков: "))
result = {}

for _ in range(N):
    id, mass = map(int, input().split())
    if 40 <= mass <= 50:
        status = "GOOD"
    else:
        status = "BAD"
    result[id] = status

print(result)