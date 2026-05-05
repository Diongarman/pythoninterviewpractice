scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95, "Eve": 84}

top = max(scores, key = scores.get)

print(f"Top scorer is: {top}")