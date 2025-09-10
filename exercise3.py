import random
import timeit

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def menge_sort(arr):
    if len(arr) <= 1:
        return arr
        mid = len(arr) // 2
        left = menge_sort(arr[:mid])
        right = menge_sort(arr[mid:])
        return merge(left, right)
    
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

def timsort(arr):
        return sorted(arr)

def benchmark(sort_func, data, repeat=3):
    timer = timeit.Timer(lambda: sort_func(data))
    times = timer.repeat(repeat=repeat, number=1)
    return min(times)

sizes = [100, 1000, 5000, 10000]
data_types = {
    "random": lambda n: [random.randint(0, n) for _ in range(n)],
    "sorted": lambda n: list(range(n)),
    "reversed": lambda n: list(range(n, 0, -1))
}

algorithms = {
    "Insertion Sort": insertion_sort,
    "Menge Sort": menge_sort,
    "Timsort": timsort
}   

for data_name, data_gen in data_types.items():
    print(f"\n--- Data Type: {data_name} ---")
    for n in sizes:
        data = data_gen(n)
        print(f"\nSizes: {n}")
        for name, func in algorithms.items():
            if name == "Menge Sort" and n > 1000:
                print(f"    {name}: Skipped for size {n} (too slow)")
                continue
            t = benchmark(func, data)
            print(f"{name}: {t:.6f} seconds")
