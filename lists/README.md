# Python List Practice

A collection of hand-selected Python list exercises.

Each exercise has:
- a short problem statement
- the starting input
- the expected output
- a matching Python file

---

## Exercise 2 — Perform List Manipulation

**Python file:** `exercise2.py`

### Goal
Practice the main ways to modify a Python list:
- update an element
- append to the end
- insert at a specific position
- remove by value
- remove by index

### Problem
Take the list below and apply these five actions in order:

1. Change the second element to `200`
2. Append `600` to the end
3. Insert `300` at index `2`
4. Remove `600` by value
5. Remove the element at index `0`

### Input
```python
[100, 50, 400, 500]
```
### Expected output
```python
Updated (Change): [100, 200, 400, 500]
Updated (Append): [100, 200, 400, 500, 600]
Updated (Insert): [100, 200, 300, 400, 500, 600]
Updated (Remove 600): [100, 200, 300, 400, 500]
Updated (Remove Index 0): [200, 300, 400, 500]
```


## Exercise 3 — Sum and Average of All Numbers in a List

**Python file:** `exercise3.py`

### Goal
Practice basic aggregation on a list:
- calculate the total sum
- calculate the arithmetic mean (average)

### Problem
Given a list of numbers, compute:

1. The **sum** of all numbers in the list
2. The **average** of all numbers in the list

### Input
```python
[10, 20, 30, 40, 50]
```

### Expected output
```text
Sum: 150
Average: 30.0
```

### Key ideas
- Aggregation means combining many values into a smaller summary.
- `sum()` gives the total of all elements.
- Average is calculated as:

```python
sum(numbers) / len(numbers)
```

### Notes
This is a foundational exercise because summarising data with totals and averages appears constantly in Python, analytics, and data science work.


## Exercise 5 — Calculate the Product of All Elements

**Python file:** `exercise5.py`

### Goal
Practice multiplying all values in a list together using an accumulator.

### Problem
Given a list of numbers, multiply every element together to find the final product.

### Input
```python
[2, 3, 5, 7]
```

### Expected output
```text
Product: 210
```

### Key ideas
- A **product** combines values through multiplication instead of addition.
- This exercise is good practice for using an **accumulator variable** inside a loop.
- Unlike `sum()`, product is often built manually.

### Notes
This helps build intuition for iterative computation, where you keep updating one running result as you move through a collection.


## Exercise 6 — Count Even and Odd Numbers

**Python file:** `exercise6.py`

### Goal
Practice iterating through a list and classifying numbers as even or odd.

### Problem
Given a list of integers, count:

1. How many numbers are **even**
2. How many numbers are **odd**

### Input
```python
[10, 21, 4, 45, 66, 93, 11]
```

### Expected output
```text
Even numbers: 3
Odd numbers: 4
```

### Key ideas
- The **modulo operator** `%` gives the remainder after division.
- A number is **even** if `number % 2 == 0`.
- A number is **odd** if `number % 2 != 0`.
- This is a basic example of **filtering** or **categorising** data.

### Notes
This exercise introduces flow control with `if` statements and helps build a common programming pattern: loop through data, test a condition, and update counters.


## Exercise 7 — Reverse a List

**Python file:** `exercise7.py`

### Goal
Practice reversing the order of elements in a list.

### Problem
Given a list, reverse the order of its elements.

### Input
```python
[100, 200, 300, 400, 500]
```

### Expected output
```text
Reversed List: [500, 400, 300, 200, 100]
```

### Key ideas
- Reversing a list is a common operation in programming and data structures.
- Python offers more than one way to reverse a list:
  - `reverse()` changes the original list in place
  - slicing with `[::-1]` creates a new reversed list
- Understanding the difference matters for memory use and whether you want to preserve the original list.

### Notes
This exercise helps build intuition around list order, mutation, and the difference between modifying existing data and creating a new version.


## Exercise 8 — Sort a List of Numbers

**Python file:** `exercise8.py`

### Goal
Practice sorting numbers in ascending order.

### Problem
Given a list of numbers, sort the list from lowest to highest.

### Input
```python
[56, 12, 89, 3, 22]
```

### Expected output
```text
Sorted List: [3, 12, 22, 56, 89]
```

### Key ideas
- Sorting puts data into a useful, predictable order.
- Sorted data is easier to read, compare, and search.
- In Python:
  - `sort()` changes the original list
  - `sorted()` returns a new sorted list
- Python uses **Timsort**, an efficient built-in sorting algorithm.

### Notes
Sorting is a foundational operation in programming and appears everywhere from analytics to search systems.

## Exercise 8 Extension 1 — Sort a List of Tuples by Multiple Keys

**Python file:** `exercise8_extension.py`

### Goal
Practice sorting structured data using more than one rule.

### Problem
Given a list of tuples, sort by:

1. the **second item** in **descending** order
2. then the **first item** in **ascending** order

### Input
```python
[('Horror', 2), ('Romance', 2), ('Comedy', 2), ('History', 2), ('Adventure', 1), ('Action', 3)]
```

### Expected output
```text
Sorted Tuples:
[('Action', 3), ('Comedy', 2) ,('History', 2),('Horror', 2), ('Romance', 2), ('Adventure', 1), ]

```

### Source

https://stackoverflow.com/questions/70314727/how-can-i-sort-a-list-by-the-second-item-descending-and-first-one-ascending

### Key ideas
- Python can sort using a custom `key`.
- When sorting tuples by multiple conditions, the key can itself be a tuple.
- To sort the second item descending, you can negate it if it is numeric.
- To sort the first item ascending, leave it as normal.

### Notes
This is a very useful real-world pattern. It appears when ranking rows by one metric and breaking ties with another field, such as sorting players by score and then by name.

## Exercise 8 Extension 2 — Sort a List of Tuples by Multiple Keys

**Python file:** `exercise8_extension2.py`

### Goal
Practice sorting tuple data with a primary sort key and a tie-breaker.

### Problem
Given a list of tuples, sort by:

1. the **second item** in **ascending** order
2. then the **first item** in **descending** order

### Input
```python
[('a', 2), ('c', 1), ('b', 1), ('d', 2)]
```

### Expected output
```text
Sorted Tuples: [('c', 1), ('b', 1), ('d', 2), ('a', 2)]
```

### Key ideas
- You can sort structured data using a custom `key`.
- The first rule is the primary sort.
- The second rule acts as a tie-breaker.
- Multi-key sorting is common when ordering records by one field and resolving ties with another.

### Notes
This is similar to real-world cases like sorting employees by salary band and then by name, or sorting products by rating and then by title.