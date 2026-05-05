product = {"id": 101, "name": "Laptop", "price": 999, "stock": 50, "warehouse": "A3"}

rmv = ["stock", "warehouse"]

for e in rmv:
    product.pop(e)

print(product)