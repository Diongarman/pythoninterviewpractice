stock = {"apples": 34, "bananas": 12, "oranges": 57, "grapes": 8, "mangoes": 23}

item = min(stock, key=stock.get)
item_tuple = min(stock.items(),key=lambda i: i[1]) #if you want both key and value

#The key parameter tells min() what value to use for comparison instead of the raw iteration item

print(f"Lowest stock item: {item}")
print(item_tuple)