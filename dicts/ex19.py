scores = {"Alice": 82, "Bob": 45, "Carol": 91, "Dave": 58, "Eve": 73}

#only keep values over 60

s = {k:v for k,v in scores.items() if v > 60}
print(s)