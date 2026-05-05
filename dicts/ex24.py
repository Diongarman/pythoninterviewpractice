d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 20, "d": 40}

diff_keys = d1.keys() - d2.keys()

print(f"Keys in d1 only: {diff_keys}")