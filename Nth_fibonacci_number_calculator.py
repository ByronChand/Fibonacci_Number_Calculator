def fibonacci(n):
    # Initialize the Fibonacci sequence with the first two numbers
    sequence = [0, 1]

    # Handle edge cases for n = 0 or n = 1
    if n == 0:
        return 0
    elif n == 1:
        return 1

    # Use a loop to compute Fibonacci numbers iteratively
    # Starting from index 2 up to n
    for i in range(2, n + 1):
        # Each number is the sum of the previous two numbers
        next_number = sequence[i - 1] + sequence[i - 2]
        # Append the new number to the sequence list
        sequence.append(next_number)

    # Return the n-th Fibonacci number
    return sequence[n]

# Example test cases
print(fibonacci(0))   # Output: 0
print(fibonacci(1))   # Output: 1
print(fibonacci(2))   # Output: 1
print(fibonacci(3))   # Output: 2
print(fibonacci(5))   # Output: 5
print(fibonacci(10))  # Output: 55
print(fibonacci(15))  # Output: 610
