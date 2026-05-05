inventory = {"apples": 12, "bananas": 7, "oranges": 19, "grapes": 7, "mangoes": 19, "pears": 10}

best_score = max(inventory.values())
top_scores = [k for k,v in inventory.items() if v == best_score ]

print(f"Highest stock items: {top_scores}")

lowest_score = min(inventory.values())
lowest_scores = [k for k,v in inventory.items() if v == lowest_score]

print(f"Lowest stock items: {lowest_scores}")

