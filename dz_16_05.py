# 05 Два водителя

route1 = set(input("Маршрут первого водителя: ").split())
route2 = set(input("Маршрут второго водителя: ").split())
common_cities = sorted(route1 & route2)
print(common_cities)