# Fibonacci Number Calculator

## Overview

The **Fibonacci Number Calculator** is a Python program that computes the **n-th number in the Fibonacci sequence** using a dynamic programming approach. This approach ensures efficient computation by storing previously calculated numbers and avoids the overhead of recursion.

The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding numbers:

```
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
```

---

## Features

* Computes the **n-th Fibonacci number** for any non-negative integer `n`.
* Uses **iterative dynamic programming** for optimal performance.
* Handles edge cases like `n = 0` and `n = 1`.
* Stores all computed Fibonacci numbers in a list for reference.
* Avoids recursion to prevent stack overflow for larger values of `n`.

---

## Requirements

* Python 3.x
* No additional libraries are required.

---

## Installation

1. Clone or download this repository.
2. Open a terminal or command prompt.
3. Navigate to the directory containing the script.
4. Run the script using Python:

```bash
python fibonacci_calculator.py
```

---

## Usage

Import the function and call it with a positive integer:

```python
from fibonacci_calculator import fibonacci

# Get the 10th Fibonacci number
result = fibonacci(10)
print(result)  # Output: 55
```

---

### Function Definition

```python
def fibonacci(n):
    """
    Compute the n-th Fibonacci number iteratively.

    Parameters:
    n (int): A non-negative integer indicating the position in the Fibonacci sequence.

    Returns:
    int: The n-th Fibonacci number.
    """
```

---

### How It Works

1. **Initialization:**
   The sequence list starts with the first two Fibonacci numbers `[0, 1]`.

2. **Edge Case Handling:**
   If `n` is `0` or `1`, the function returns `0` or `1` immediately.

3. **Iterative Calculation:**
   For `n >= 2`, the function calculates each Fibonacci number as the sum of the previous two numbers and appends it to the sequence list.

4. **Return Value:**
   The function returns the number at index `n` of the sequence list.

---

## Examples

```python
fibonacci(0)   # Output: 0
fibonacci(1)   # Output: 1
fibonacci(2)   # Output: 1
fibonacci(3)   # Output: 2
fibonacci(5)   # Output: 5
fibonacci(10)  # Output: 55
fibonacci(15)  # Output: 610
```

---

## Advantages

* **Efficient:** Iterative approach runs in **O(n)** time.
* **Safe:** No recursion, so no risk of stack overflow.
* **Flexible:** Can be easily adapted to calculate larger Fibonacci numbers or optimized further for memory efficiency.

---

## Optional Optimization

For extremely large `n`, you can optimize memory usage by only storing the last two numbers instead of the full sequence. This reduces space complexity from **O(n)** to **O(1)**.