tups = [('Horror', 2), ('Romance', 2), ('Comedy', 2), ('History', 2), ('Adventure', 1), ('Action', 3)]

print(sorted(tups, key=lambda x: (-x[1], x[0])))

# lambda x: (-x[1], x[0])
#           ^      ^ sort in ascending order for value at `0`th index
#           ^ sort in descending order for value at `1`st index