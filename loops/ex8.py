list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10

tally = 0

for e in list1:
    if e == target:
        tally+=1
        
        
print(f"{target} appears {tally} times")