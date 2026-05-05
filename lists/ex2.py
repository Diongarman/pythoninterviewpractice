l = [100, 50, 400, 500]

#1
l[1] = 200

print(f"Updated (Change): {l}")

#2
l.append(600)
print(f"Updated (Append): {l}")

#3
l.insert(2, 300)
print(f"Updated (Insert): {l}")

#4
l.remove(600)
print(f"Updated (Remove 600): {l}")

#5
del l[0]
print(f"Updated (Remove Index 0): {l}")