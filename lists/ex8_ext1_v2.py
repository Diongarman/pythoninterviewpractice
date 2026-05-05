import operator
tups = [('Horror', 2), ('Romance', 2), ('Comedy', 2), ('History', 2), ('Adventure', 1), ('Action', 3)]

#note order matters here
tups.sort(key=operator.itemgetter(0))
tups.sort(key=operator.itemgetter(1), reverse =True)

print(tups)