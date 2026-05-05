keys = ["name", "age", "city", "country"]
values = ["Bob", 25, "London"]


zipped = dict(zip(keys, values))
print(zipped)
# print(f"Elements lost: {len(list1) - len(zipped)} from list1")
