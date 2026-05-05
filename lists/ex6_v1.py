nums = [10, 21, 4, 45, 66, 93, 11]

evens = [num for num in nums if num % 2 == 0]
odds = [num for num in nums if num % 2 != 0]
# result = ['Even' if n % 2 == 0 else 'Odd' for n in a] 


print(f"Even numbers: {len(evens)}")
print(f"Odd numbers: {len(odds)}")

# >>> l = [22, 13, 45, 50, 98, 69, 43, 44, 1]
# >>> [x+1 if x >= 45 else x+5 for x in l]
# [27, 18, 46, 51, 99, 70, 48, 49, 6]