"""
Recursion Time Complexity
---------------------------------------
Recursive function ki time complexity depend karti hai:
  1. Function kitni baar khud ko call karta hai (kitne recursive calls)
  2. Har call mein input kitna chota hota hai

Yahan 3 examples hain jo alag-alag complexity dikhate hain:

  Example 1: Factorial          -> O(n)        [Linear Recursion]
  Example 2: Fibonacci (naive)  -> O(2^n)       [Exponential Recursion]
  Example 3: Binary Search      -> O(log n)     [Divide and Conquer]
"""

import time


# ---------------------------------------------------------
# Example 1: Factorial -> O(n)
# ---------------------------------------------------------
# Har call mein n, (n-1) hota hai. Total n calls hoti hain -> O(n)
def factorial(n):
    if n <= 1:                      # base case
        return 1
    return n * factorial(n - 1)     # 1 recursive call, problem size 1 kam hoti hai


# ---------------------------------------------------------
# Example 2: Fibonacci (Naive/Simple) -> O(2^n)
# ---------------------------------------------------------
# Har call 2 nayi calls banati hai -> tree exponentially badhta hai
def fibonacci_naive(n):
    if n <= 1:                      # base case
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)   # 2 recursive calls


# ---------------------------------------------------------
# Example 3: Binary Search (Recursive) -> O(log n)
# ---------------------------------------------------------
# Har call mein problem size AADHA ho jata hai -> O(log n)
def binary_search_recursive(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low > high:                  # base case: nahi mila
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)   # aadha part
    else:
        return binary_search_recursive(arr, target, low, mid - 1)    # aadha part


# ---------------------------------------------------------
# Demo: Time compare karte hain teeno recursion types ka
# ---------------------------------------------------------
if __name__ == "__main__":

    # --- O(n) Factorial ---
    print("=" * 55)
    print("Example 1: Factorial -> O(n) Linear Recursion")
    print("=" * 55)
    for n in [5, 10, 15, 20]:
        start = time.perf_counter()
        result = factorial(n)
        end = time.perf_counter()
        print(f"n={n:<5} factorial={result:<25} time={end-start:.8f}s")

    # --- O(2^n) Fibonacci ---
    print("\n" + "=" * 55)
    print("Example 2: Fibonacci (naive) -> O(2^n) Exponential Recursion")
    print("=" * 55)
    for n in [10, 20, 25, 30]:
        start = time.perf_counter()
        result = fibonacci_naive(n)
        end = time.perf_counter()
        print(f"n={n:<5} fibonacci={result:<15} time={end-start:.6f}s")
    print("\nDekho -> n thoda sa badhne par bhi (25->30) time BAHUT zyada badh gaya.")
    print("Yehi O(2^n) exponential growth hai (O(n) aur O(n^2) se kahin zyada slow).")

    # --- O(log n) Binary Search ---
    print("\n" + "=" * 55)
    print("Example 3: Binary Search -> O(log n) Divide and Conquer")
    print("=" * 55)
    for size in [1000, 100000, 10000000]:
        arr = list(range(size))
        target = size - 1     # worst case: last element dhoondhna

        start = time.perf_counter()
        result = binary_search_recursive(arr, target)
        end = time.perf_counter()
        print(f"size={size:<12} found_at_index={result:<12} time={end-start:.8f}s")
    print("\nDekho -> size 1000 se 1 crore (10,000x) badha, par time barely badha.")
    print("Yehi O(log n) hai -> bahut fast, kyunki har step mein aadha data discard hota hai.")
