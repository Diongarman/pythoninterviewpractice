from functools import reduce

nums = [2, 3, 5, 7]

def product(prod, nex):
    return prod * nex

result = reduce(product, nums)

print(f"Product: {result}")