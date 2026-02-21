import random
import time
import matplotlib.pyplot as plt
import copy
import math

# --- Sorting Algorithms ---

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def quick_sort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# --- Radix Sort (Integers) ---

def counting_sort_for_radix(arr, exp, verbose=False):
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    # Store count of occurrences
    for i in range(n):
        index = (arr[i] // exp)
        count[index % 10] += 1
    
    if verbose: print(f"  [Auxiliary] Count array for digit place {exp}: {count}")

    # Change count[i] so that count[i] contains actual position
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build the output array
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp)
        output[count[index % 10] - 1] = arr[i]
        count[index % 10] -= 1
        i -= 1

    for i in range(n):
        arr[i] = output[i]
    
    if verbose: print(f"  [Update] Array after sorting digit {exp}: {arr}")

def radix_sort(arr, verbose=False):
    if not arr: return arr
    max1 = max(arr)
    exp = 1
    if verbose: print(f"Input Array: {arr}")
    while max1 // exp > 0:
        counting_sort_for_radix(arr, exp, verbose)
        exp *= 10
    if verbose: print(f"Output Array: {arr}\n" + "-"*30)
    return arr

# --- Bucket Sort (Floats [0, 1)) ---

def bucket_sort(arr, verbose=False):
    if verbose: print(f"Input Array: {arr}")
    n = len(arr)
    if n <= 0: return arr
    
    # 1. Create empty buckets
    buckets = [[] for _ in range(n)]
    
    # 2. Put array elements in different buckets
    for i in range(n):
        idx = int(n * arr[i])
        if idx >= n: idx = n - 1 # Safety cap
        buckets[idx].append(arr[i])
    
    if verbose: 
        print(f"  [Auxiliary] Buckets after scatter:")
        for b_i, b in enumerate(buckets):
            print(f"    Bucket {b_i}: {b}")

    # 3. Sort individual buckets
    for i in range(n):
        buckets[i] = insertion_sort(buckets[i])

    if verbose:
        print(f"  [Update] Buckets after internal sorting:")
        for b_i, b in enumerate(buckets):
            print(f"    Bucket {b_i}: {b}")

    # 4. Concatenate
    k = 0
    for i in range(n):
        for j in range(len(buckets[i])):
            arr[k] = buckets[i][j]
            k += 1
            
    if verbose: print(f"Output Array: {arr}\n" + "-"*30)
    return arr

# --- Execution ---

# 1. Verbose Run (Size 10)
print("=== 1. RADIX SORT (Input size 10) ===")
radix_input = [random.randint(10, 999) for _ in range(10)]
radix_sort(copy.deepcopy(radix_input), verbose=True)

print("=== 2. BUCKET SORT (Input size 10) ===")
bucket_input = [round(random.random(), 2) for _ in range(10)]
bucket_sort(copy.deepcopy(bucket_input), verbose=True)

# 2. Performance Comparison
sizes = [10, 100, 1000, 2500, 5000] # Increasing sizes
print(f"=== Running Performance Comparison on sizes: {sizes} ===")

times_radix = []
times_insertion = []
times_bucket = []
times_quick = []

for s in sizes:
    # Data for Radix/Insertion (Integers)
    data_int = [random.randint(0, 100000) for _ in range(s)]
    
    # Radix Time
    arr_c = data_int[:]
    start = time.time()
    radix_sort(arr_c, verbose=False)
    times_radix.append(time.time() - start)
    
    # Insertion Time
    arr_c = data_int[:]
    start = time.time()
    insertion_sort(arr_c)
    times_insertion.append(time.time() - start)

    # Data for Bucket/Quick (Floats)
    data_float = [random.random() for _ in range(s)]

    # Bucket Time
    arr_c = data_float[:]
    start = time.time()
    bucket_sort(arr_c, verbose=False)
    times_bucket.append(time.time() - start)

    # Quick Time
    arr_c = data_float[:]
    start = time.time()
    quick_sort(arr_c)
    times_quick.append(time.time() - start)

# Plotting
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(sizes, times_radix, label='Radix Sort', marker='o')
ax1.plot(sizes, times_insertion, label='Insertion Sort', marker='x')
ax1.set_title('Radix vs Insertion Sort (Integers)')
ax1.set_xlabel('Input Size')
ax1.set_ylabel('Time (s)')
ax1.legend()
ax1.grid(True)

ax2.plot(sizes, times_bucket, label='Bucket Sort', marker='o')
ax2.plot(sizes, times_quick, label='Quick Sort', marker='x')
ax2.set_title('Bucket vs Quick Sort (Floats)')
ax2.set_xlabel('Input Size')
ax2.set_ylabel('Time (s)')
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.show()