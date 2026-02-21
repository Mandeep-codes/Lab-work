import random
import time
import matplotlib.pyplot as plt


def bubble_sort(data):
    arr = data[:]
    n = len(arr)
    passes = 0
    comparisons = 0
    swaps = 0

    start = time.perf_counter()

    for i in range(n):
        passes += 1
        for j in range(n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1

    end = time.perf_counter()
    return passes, comparisons, swaps, end - start


def selection_sort(data):
    arr = data[:]
    n = len(arr)
    passes = 0
    comparisons = 0
    swaps = 0

    start = time.perf_counter()

    for i in range(n):
        passes += 1
        min_pos = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_pos]:
                min_pos = j
        if min_pos != i:
            arr[i], arr[min_pos] = arr[min_pos], arr[i]
            swaps += 1

    end = time.perf_counter()
    return passes, comparisons, swaps, end - start


def insertion_sort(data):
    arr = data[:]
    n = len(arr)
    passes = 0
    comparisons = 0
    swaps = 0

    start = time.perf_counter()

    for i in range(1, n):
        passes += 1
        current = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > current:
                arr[j + 1] = arr[j]
                swaps += 1
                j -= 1
            else:
                break
        arr[j + 1] = current

    end = time.perf_counter()
    return passes, comparisons, swaps, end - start


sizes = [10, 20, 30, 40, 50, 75, 100, 150, 200, 300]

bubble_data = {"passes": [], "comparisons": [], "swaps": [], "time": []}
selection_data = {"passes": [], "comparisons": [], "swaps": [], "time": []}
insertion_data = {"passes": [], "comparisons": [], "swaps": [], "time": []}

for n in sizes:
    numbers = [random.randint(1, 1000) for _ in range(n)]

    p, c, s, t = bubble_sort(numbers)
    bubble_data["passes"].append(p)
    bubble_data["comparisons"].append(c)
    bubble_data["swaps"].append(s)
    bubble_data["time"].append(t)

    p, c, s, t = selection_sort(numbers)
    selection_data["passes"].append(p)
    selection_data["comparisons"].append(c)
    selection_data["swaps"].append(s)
    selection_data["time"].append(t)

    p, c, s, t = insertion_sort(numbers)
    insertion_data["passes"].append(p)
    insertion_data["comparisons"].append(c)
    insertion_data["swaps"].append(s)
    insertion_data["time"].append(t)


def draw_graph(values1, values2, values3, ylabel, title):
    plt.figure()
    plt.plot(sizes, values1, marker="o", label="Bubble Sort")
    plt.plot(sizes, values2, marker="o", label="Selection Sort")
    plt.plot(sizes, values3, marker="o", label="Insertion Sort")
    plt.xlabel("Array Size")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.show()


draw_graph(
    bubble_data["passes"],
    selection_data["passes"],
    insertion_data["passes"],
    "Number of Passes",
    "Passes vs Array Size"
)

draw_graph(
    bubble_data["comparisons"],
    selection_data["comparisons"],
    insertion_data["comparisons"],
    "Number of Comparisons",
    "Comparisons vs Array Size"
)

draw_graph(
    bubble_data["swaps"],
    selection_data["swaps"],
    insertion_data["swaps"],
    "Number of Swaps",
    "Swaps vs Array Size"
)

draw_graph(
    bubble_data["time"],
    selection_data["time"],
    insertion_data["time"],
    "Time (seconds)",
    "Time Taken vs Array Size"
)

