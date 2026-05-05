d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"a": 1, "b": 99, "c": 3}

common_keys = set(d1) & set(d2)

common = {k:d1[k] for k in common_keys if d1[k] == d2[k]}
print("Intersection:", common)