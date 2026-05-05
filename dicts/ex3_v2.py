keys = ["name", "age", "city"]
values = ["Bob", 25, "London"]

d = {k:v for k,v in zip(keys, values) }
print(d)