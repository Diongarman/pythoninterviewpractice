# Python Dictionaries Basics Practice

This README contains hands-on dictionary exercises to help build fluency with Python dictionaries.

Dictionaries are one of the most important Python data types. They store data as **key-value pairs**, making them useful for records, lookups, counts, grouping, configuration, and many everyday programming tasks.

Each exercise includes:
- a problem statement
- the purpose of the exercise
- given input
- expected output

---

## Exercise 1: Basic Dictionary Operations

### Problem Statement
Write a Python program to add a new key-value pair to a dictionary, modify an existing value, and access a specific key.

### Purpose
Learn and practice the most fundamental dictionary operations such as insertion, update, and lookup, which form the backbone of working with key-value data in Python.

### Given Input
```python
student = {"name": "Alice", "age": 20, "grade": "B"}

### Expected output
```text
{"name": "Alice", "age": 21, "grade": "B", "city": "New York"}
Name: Alice
```


## Exercise 2: Dictionary Operations

### Problem Statement
Write a Python program to remove a specific key from a dictionary, retrieve all key-value pairs, and check whether a given key exists.

### Purpose
This builds familiarity with essential dictionary methods like `pop()`, `items()`, and the `in` operator, which are routinely used when processing and validating structured data.

### Given Input
```python
car = {"brand": "Toyota", "model": "Camry", "year": 2022, "color": "blue"}

### Expected output
{'brand': 'Toyota', 'model': 'Camry', 'year': 2022}
dict_items([('brand', 'Toyota'), ('model', 'Camry'), ('year', 2022)])
'brand' exists: True
'color' exists: False
```

## Exercise 3: Dictionary from Two Lists

### Problem Statement
Write a Python program to create a dictionary by mapping two equal-length lists, one containing keys and the other containing values.

### Purpose
Learn how to construct a dictionary dynamically from existing data, a common pattern when importing tabular data, pairing labels with values, or building lookup tables.

### Given Input
```python
keys = ["name", "age", "city"]
values = ["Bob", 25, "London"]

### Expected output
{'name': 'Bob', 'age': 25, 'city': 'London'}
```

## Extension Exercise 3.1: Build a Dictionary Safely from Unequal Lists

### Problem Statement
Write a Python program to create a dictionary from two lists, but this time the lists may be different lengths. Only pair elements up to the shortest list.

### Purpose
This introduces a more realistic case. In real programs, data sources are not always perfectly aligned. This exercise helps you understand how to build dictionaries safely using `zip()` without assuming both lists have the same number of elements.

### Given Input
```python
keys = ["name", "age", "city", "country"]
values = ["Bob", 25, "London"]

{'name': 'Bob', 'age': 25, 'city': 'London'}
```
## Exercise 5: Merge Dictionaries

### Problem Statement
Write a Python program to combine two dictionaries into a single dictionary. If both dictionaries share a key, the value from the second dictionary should take precedence.

### Purpose
Merging dictionaries is a frequent task in configuration management, data aggregation, and API response handling, making it essential to know the available approaches and their precedence rules.

### Given Input
```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
```
### Expected output

```python
{'a': 1, 'b': 3, 'c': 4}
```

## Exercise 8: Initialize Dictionary with Default Values

### Problem Statement
Write a Python program to create a dictionary from a list of keys, assigning the same default value to every key.

### Purpose
Initializing dictionaries with default values is a common setup step in counting, scoring, and configuration tasks. It ensures every expected key exists before any data is processed.

### Given Input
`keys = ["math", "science", "english", "history"]`  
`default = 0`

### Expected Output
`{'math': 0, 'science': 0, 'english': 0, 'history': 0}`


## Exercise 10: Delete a List of Keys

### Problem Statement
Write a Python program to remove multiple specific keys from a dictionary in one operation.

### Purpose
Bulk key removal is useful when filtering out sensitive fields before logging, stripping unwanted metadata from API responses, or trimming a record down to only the fields your application needs.

### Given Input
`product = {"id": 101, "name": "Laptop", "price": 999, "stock": 50, "warehouse": "A3"}`  
Remove keys: `["stock", "warehouse"]`

### Expected Output
`{'id': 101, 'name': 'Laptop', 'price': 999}`

## Exercise 12: Sum All Values

### Problem Statement
Write a Python program to calculate the total of all numerical values stored in a dictionary.

### Purpose
Summing dictionary values is a fundamental aggregation operation used in budgeting, scorekeeping, inventory totals, and any scenario where a collection of labelled numeric measurements must be combined into a single figure.

### Given Input
`expenses = {"rent": 1200, "food": 300, "transport": 150, "utilities": 200}`

### Expected Output
`Total expenses: 1850`

## Exercise 13: Extract Subset of Keys

### Problem Statement
Write a Python program to create a new dictionary containing only a specified subset of keys from an existing dictionary.

### Purpose
Extracting a key subset is essential when preparing data for display, serialisation, or an API call. You often need to expose only certain fields from a larger record while keeping the original intact.

### Given Input
`user = {"id": 42, "username": "jdoe", "email": "jdoe@example.com", "password": "s3cr3t", "joined": "2021-03-15"}`  
Extract only: `["id", "username", "email"]`

### Expected Output
`{'id': 42, 'username': 'jdoe', 'email': 'jdoe@example.com'}`

## Exercise 14: Map Two Lists (`zip`)

### Problem Statement
Write a Python program that uses `zip()` to combine a list of keys and a list of values into a single dictionary.

### Purpose
Mapping two parallel lists into a dictionary with `zip()` is a pattern that appears constantly when processing tabular data. For example, you might pair a header row with a data row read from a CSV file to produce a named-field record.

### Given Input
`attributes = ["brand", "model", "year", "color"]`  
`details = ["Honda", "Civic", 2023, "silver"]`

### Expected Output
`{'brand': 'Honda', 'model': 'Civic', 'year': 2023, 'color': 'silver'}`

## Exercise 15: Count Character Frequencies

### Problem Statement
Write a Python program to count how many times each character appears in a given string, storing the results in a dictionary.

### Purpose
Character frequency counting is a foundational technique used in text analysis, data compression algorithms, cryptography, and natural language processing, making it an essential pattern to master early.

### Given Input
`text = "hello world"`

### Expected Output
`{'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}`

## Exercise 18: Dictionary Comprehension

### Problem Statement
Write a Python program to generate a dictionary of the squares of numbers from 1 to 10 using a dictionary comprehension in a single line.

### Purpose
Dictionary comprehensions offer a concise, readable alternative to building dictionaries with loops. Mastering this syntax is valuable for data transformation tasks where keys and values are derived from a common iterable.

### Given Input
Numbers `1` through `10` (generated with `range()`)

### Expected Output
`{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}`

## Exercise 19: Filter Dictionary

### Problem Statement
Write a Python program to create a new dictionary containing only the key-value pairs from an existing dictionary where the value meets a specified condition.

### Purpose
Filtering dictionaries by value is a common data-cleaning and reporting operation. For example, keeping only high-scoring entries, retaining active records, or isolating items above a threshold before further processing.

### Given Input
`scores = {"Alice": 82, "Bob": 45, "Carol": 91, "Dave": 58, "Eve": 73}`  
Keep only scores greater than `60`

### Expected Output
`{'Alice': 82, 'Carol': 91, 'Eve': 73}`

## Exercise 20: Key of Minimum Value

### Problem Statement
Write a Python program to find the key associated with the smallest numerical value in a dictionary.

### Purpose
Locating the key of a minimum value is essential in ranking and optimisation tasks such as identifying the lowest-priced item, the least-visited page, or the team member with the fewest assigned tasks.

### Given Input
`stock = {"apples": 34, "bananas": 12, "oranges": 57, "grapes": 8, "mangoes": 23}`

### Expected Output
`Lowest stock item: grapes`

## Exercise 21: Key of Maximum Value

### Problem Statement
Write a Python program to find the key associated with the highest numerical value in a dictionary.

### Purpose
Finding the top-performing key is one of the most common dictionary queries used for leaderboards, determining the best-selling product, identifying the highest-scoring student, or finding the most frequent word in a text analysis.

### Given Input
`scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95, "Eve": 84}`

### Expected Output
`Top scorer: Bob`

## Extension Exercise: Find Lowest and Highest Keys, Including Ties

### Problem Statement
Write a Python program to find:
- all keys associated with the **smallest** value in a dictionary
- all keys associated with the **largest** value in a dictionary

Your program should print both the minimum group and the maximum group.

### Purpose
This builds directly on finding the key of a minimum or maximum value, but adds an important real-world complication: **ties**. In practice, several items may share the same lowest or highest value, so you often need all matching keys rather than just the first one returned by `min()` or `max()`.

### Given Input
`inventory = {"apples": 12, "bananas": 7, "oranges": 19, "grapes": 7, "mangoes": 19, "pears": 10}`

### Expected Output
`Lowest stock items: ['bananas', 'grapes']`  
`Highest stock items: ['oranges', 'mangoes']`

## Exercise 23: Find Common Keys

### Problem Statement
Write a Python program to identify all keys that are present in both of two given dictionaries.

### Purpose
This exercise builds your understanding of dictionary views and set operations, which are widely used when comparing datasets, merging configurations, or validating overlapping fields.

### Given Input
`d1 = {"a": 1, "b": 2, "c": 3}`  
`d2 = {"b": 20, "c": 30, "d": 40}`

### Expected Output
`Common keys: {'b', 'c'}`

## Exercise 24: Dictionary Difference

### Problem Statement
Write a Python program to find all keys that exist in the first dictionary but are absent from the second dictionary.

### Purpose
This exercise trains you to use set difference on dictionary views, a practical skill for detecting missing fields when comparing records, configuration files, or API payloads.

### Given Input
`d1 = {"a": 1, "b": 2, "c": 3}`  
`d2 = {"b": 20, "d": 40}`

### Expected Output
`Keys only in d1: {'a', 'c'}`

## Exercise 25: Dictionary Intersection

### Problem Statement
Write a Python program to create a new dictionary containing only the key-value pairs that are identical in both input dictionaries.

### Purpose
This exercise deepens your understanding of dictionary views and dictionary comprehensions, useful when reconciling two data sources and keeping only the entries they fully agree on.

### Given Input
`d1 = {"a": 1, "b": 2, "c": 3}`  
`d2 = {"a": 1, "b": 99, "c": 3}`

### Expected Output
`{'a': 1, 'c': 3}`







