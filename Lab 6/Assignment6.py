import random
import matplotlib.pyplot as plt

# COUNT INVERSIONS USING DIVIDE & CONQUER
def merge_count(arr):
    if len(arr) <= 1:
        return arr, 0
    
    mid = len(arr) // 2
    left, inv_left = merge_count(arr[:mid])
    right, inv_right = merge_count(arr[mid:])
    
    merged, inv_split = merge(left, right)
    
    return merged, inv_left + inv_right + inv_split


def merge(left, right):
    i = j = inv = 0
    merged = []
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            inv += len(left) - i
            j += 1
    
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged, inv


# INSERTION SORT (count swaps)

def insertion_sort(arr):
    A = arr.copy()
    swaps = 0
    
    for i in range(1, len(A)):
        key = A[i]
        j = i - 1
        
        while j >= 0 and A[j] > key:
            A[j+1] = A[j]
            swaps += 1
            j -= 1
        
        A[j+1] = key
    
    return swaps


#SELECTION SORT (count swaps)

def selection_sort(arr):
    A = arr.copy()
    swaps = 0
    
    for i in range(len(A)):
        min_index = i
        for j in range(i+1, len(A)):
            if A[j] < A[min_index]:
                min_index = j
        
        if min_index != i:
            A[i], A[min_index] = A[min_index], A[i]
            swaps += 1
    
    return swaps


#QUICK SORT (count swaps)
def quick_sort(arr):
    A = arr.copy()
    swaps = [0]
    
    def quick(low, high):
        if low < high:
            pi = partition(low, high)
            quick(low, pi-1)
            quick(pi+1, high)
    
    def partition(low, high):
        pivot = A[high]
        i = low - 1
        
        for j in range(low, high):
            if A[j] <= pivot:
                i += 1
                A[i], A[j] = A[j], A[i]
                swaps[0] += 1
        
        A[i+1], A[high] = A[high], A[i+1]
        swaps[0] += 1
        
        return i+1
    
    quick(0, len(A)-1)
    return swaps[0]



sizes = [10, 50, 100, 200, 400, 800, 1000, 1500, 2000, 3000]

inv_counts = []
ins_counts = []
sel_counts = []
quick_counts = []

for size in sizes:
    arr = [random.randint(1, 10000) for _ in range(size)]
    
    _, inv = merge_count(arr.copy())
    inv_counts.append(inv)
    
    ins_counts.append(insertion_sort(arr))
    sel_counts.append(selection_sort(arr))
    quick_counts.append(quick_sort(arr))


plt.figure()
plt.plot(sizes, inv_counts)
plt.plot(sizes, ins_counts)
plt.plot(sizes, sel_counts)
plt.plot(sizes, quick_counts)

plt.xlabel("Array Size")
plt.ylabel("Operation Count")
plt.title("Comparison of Inversion/Swap Counts")

plt.legend(["Divide & Conquer Inversions",
            "Insertion Sort Swaps",
            "Selection Sort Swaps",
            "Quick Sort Swaps"])

plt.show()