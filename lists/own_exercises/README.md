## Exercise 1 — Pair Numbers with Their Modular Values

**Python file:** `exercise1.py`

### Goal
Practice generating tuple data where each number is paired with its modular value.

### Problem
Write a function that takes two arguments:

1. `mod_cycle_size` — the modulus to use
2. `count_to` — the maximum number to count up to

The function should return a list of tuples where:

- the **first value** is the number modulo `mod_cycle_size`
- the **second value** is the number itself

Start counting from `0` so that the modular values line up correctly with the numbers.

### Input
```python
mod_cycle_size = 3
count_to = 5
```

### Expected output
```text
Paired Values: [(0, 0), (1, 1), (2, 2), (0, 3), (1, 4), (2, 5)]
```

### Key ideas
- Modular arithmetic creates repeating patterns.
- `x % n` gives the remainder when `x` is divided by `n`.
- For modulus `3`, the pattern repeats as:
  `0, 1, 2, 0, 1, 2, ...`
- This exercise combines tuple creation, iteration, and modular arithmetic.

### Notes
This is a good exercise for understanding how repeating numeric cycles emerge naturally from `%`. It also helps distinguish between a true modular relationship and a manually repeated label sequence.