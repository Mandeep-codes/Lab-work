import random,math
import time
import matplotlib.pyplot as plt

# --- Sorting Algorithms ---

def bubble_sort(arr):
    A = arr.copy()
    n = len(A)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]
                swapped = True
        if not swapped: break

def selection_sort(arr):
    A = arr.copy()
    n = len(A)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if A[j] < A[min_idx]:
                min_idx = j
        A[i], A[min_idx] = A[min_idx], A[i]

def insertion_sort(arr):
    A = arr.copy()
    n = len(A)
    for i in range(1, n):
        key = A[i]
        j = i - 1
        while j >= 0 and key < A[j]:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = key

def counting_sort(arr):
    A = arr.copy()
    if not A: return A
    max_val = max(A)
    count = [0] * (max_val + 1)
    output = [0] * len(A)
    
    for num in A:
        count[num] += 1
        
    for i in range(1, len(count)):
        count[i] += count[i-1]
        
    for i in range(len(A) - 1, -1, -1):
        output[count[A[i]] - 1] = A[i]
        count[A[i]] -= 1

# --- Main Logic ---

sizes = [10, 100, 250, 500, 1000, 1500, 2000, 2500, 5000, 7000,]

times = {
    'Bubble': [],
    'Selection': [],
    'Insertion': [],
    'Counting': []
}

print(f"{'Size':<10} | {'Bubble':<10} | {'Select':<10} | {'Insert':<10} | {'Counting':<10}")
print("-" * 60)

for size in sizes:
    # Random values 0-5000 (Counting sort depends on range 'K')
    data = [random.randint(0, 5000) for _ in range(size)]
    
    # Bubble
    st = time.time()
    bubble_sort(data)
    t_bub = time.time() - st
    times['Bubble'].append(t_bub)
    
    # Selection
    st = time.time()
    selection_sort(data)
    t_sel = time.time() - st
    times['Selection'].append(t_sel)
    
    # Insertion
    st = time.time()
    insertion_sort(data)
    t_ins = time.time() - st
    times['Insertion'].append(t_ins)
    
    # Counting
    st = time.time()
    counting_sort(data)
    t_cnt = time.time() - st
    times['Counting'].append(t_cnt)
    
    print(f"{size:<10} | {t_bub:.5f}s   | {t_sel:.5f}s   | {t_ins:.5f}s   | {t_cnt:.5f}s")

# --- Graphing ---

plt.figure(figsize=(10, 6))
plt.plot(sizes, times['Bubble'], marker='o', label='Bubble Sort')
plt.plot(sizes, times['Selection'], marker='o', label='Selection Sort')
plt.plot(sizes, times['Insertion'], marker='o', label='Insertion Sort')
plt.plot(sizes, times['Counting'], marker='o', label='Counting Sort')

plt.title('Sorting Algorithm Performance Comparison')
plt.xlabel('Array Size')
plt.ylabel('Time (Seconds)')
plt.legend()
plt.grid(True)
plt.show()