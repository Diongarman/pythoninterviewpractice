car = {"brand": "Toyota", "model": "Camry", "year": 2022, "color": "blue"}
car.pop("color")

print(car)
print(car.items())
print(f"'brand' exists: {'brand' in car.keys()}")
print(f"'color' exists: {'color' in car.keys()}")