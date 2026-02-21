import time
import random
import matplotlib.pyplot as plt


def quick_sort_recursive(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort_recursive(left) + middle + quick_sort_recursive(right)

def quick_sort_iterative(arr):
    stack = [(0, len(arr)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            p = partition(arr, low, high)
            stack.append((low, p-1))
            stack.append((p+1, high))
    return arr

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1


def merge_sort_recursive(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort_recursive(arr[:mid])
    right = merge_sort_recursive(arr[mid:])
    return merge(left, right)

def merge_sort_iterative(arr):
    size = 1
    n = len(arr)
    while size < n:
        for i in range(0, n, 2*size):
            arr[i:i+2*size] = merge(arr[i:i+size], arr[i+size:i+2*size])
        size *= 2
    return arr

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def binary_search_recursive(arr, low, high, key):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search_recursive(arr, low, mid - 1, key)
    else:
        return binary_search_recursive(arr, mid + 1, high, key)

def binary_search_iterative(arr, key):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1


sizes = [10, 100, 1000, 10000, 100000, 200000, 300000]

qs_rec, qs_itr = [], []
ms_rec, ms_itr = [], []
bs_rec, bs_itr = [], []


for size in sizes:
    # Create array: 1 to size
    arr = list(range(1, size + 1))
    random.shuffle(arr)  

    # Quick Sort Recursive
    start = time.time()
    quick_sort_recursive(arr.copy())
    qs_rec.append(time.time() - start)

    # Quick Sort Iterative
    start = time.time()
    quick_sort_iterative(arr.copy())
    qs_itr.append(time.time() - start)

    # Merge Sort Recursive
    start = time.time()
    merge_sort_recursive(arr.copy())
    ms_rec.append(time.time() - start)

    # Merge Sort Iterative
    start = time.time()
    merge_sort_iterative(arr.copy())
    ms_itr.append(time.time() - start)

    # Binary Search 
    arr.sort()
    key = size // 2  

    start = time.time()
    binary_search_recursive(arr, 0, len(arr)-1, key)
    bs_rec.append(time.time() - start)

    start = time.time()
    binary_search_iterative(arr, key)
    bs_itr.append(time.time() - start)


print("\nSize | QS Rec | QS Itr | MS Rec | MS Itr | BS Rec | BS Itr")
print("-"*65)
for i in range(len(sizes)):
    print(f"{sizes[i]:6} | {qs_rec[i]:.6f} | {qs_itr[i]:.6f} | "
          f"{ms_rec[i]:.6f} | {ms_itr[i]:.6f} | "
          f"{bs_rec[i]:.6f} | {bs_itr[i]:.6f}")


plt.figure(figsize=(10,6))
plt.plot(sizes, qs_rec, marker='o', label="Quick Sort Recursive")
plt.plot(sizes, qs_itr, marker='o', label="Quick Sort Iterative")
plt.plot(sizes, ms_rec, marker='o', label="Merge Sort Recursive")
plt.plot(sizes, ms_itr, marker='o', label="Merge Sort Iterative")
plt.xlabel("Array Size")
plt.ylabel("Time (seconds)")
plt.title("Sorting Algorithms Time Comparison")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10,6))
plt.plot(sizes, bs_rec, marker='o', label="Binary Search Recursive")
plt.plot(sizes, bs_itr, marker='o', label="Binary Search Iterative")
plt.xlabel("Array Size")
plt.ylabel("Time (seconds)")
plt.title("Binary Search Time Comparison")
plt.legend()
plt.grid(True)
plt.show()

