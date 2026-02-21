import random
import time
import matplotlib.pyplot as plt


# Brute Force Maximum Subarray

def max_subarray_bruteforce(arr):
    n = len(arr)
    max_sum = float('-inf')
    
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += arr[j]
            if current_sum > max_sum:
                max_sum = current_sum
                
    return max_sum



# Divide and Conquer Maximum Subarray

def max_crossing_subarray(arr, left, mid, right):
    left_sum = float('-inf')
    total = 0
    
    for i in range(mid, left - 1, -1):
        total += arr[i]
        left_sum = max(left_sum, total)
    
    right_sum = float('-inf')
    total = 0
    
    for i in range(mid + 1, right + 1):
        total += arr[i]
        right_sum = max(right_sum, total)
    
    return left_sum + right_sum


def max_subarray_divide_conquer(arr, left, right):
    if left == right:
        return arr[left]
    
    mid = (left + right) // 2
    
    left_max = max_subarray_divide_conquer(arr, left, mid)
    right_max = max_subarray_divide_conquer(arr, mid + 1, right)
    cross_max = max_crossing_subarray(arr, left, mid, right)
    
    return max(left_max, right_max, cross_max)


#Performance Comparison
sizes = [10, 50, 100, 200, 400, 800, 1200, 1600, 2000, 2500, 3000, 4000, 5000]

brute_times = []
dc_times = []

print("Running performance comparison...\n")

for size in sizes:
    
    # Generate random array with negative and positive values
    arr = [random.randint(-100, 100) for _ in range(size)]
    
    # Brute Force Timing
    start = time.perf_counter()
    max_subarray_bruteforce(arr)
    brute_times.append(time.perf_counter() - start)
    
    # Divide & Conquer Timing
    start = time.perf_counter()
    max_subarray_divide_conquer(arr, 0, len(arr) - 1)
    dc_times.append(time.perf_counter() - start)


# Plot Graph

plt.figure(figsize=(8,5))

plt.plot(sizes, brute_times, marker='o', label="Brute Force O(n²)")
plt.plot(sizes, dc_times, marker='x', label="Divide & Conquer O(n log n)")

plt.xlabel("Input Size")
plt.ylabel("Time (seconds)")
plt.title("Maximum Subarray: Brute Force vs Divide & Conquer")
plt.legend()
plt.grid(True)

plt.show()