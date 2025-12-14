# from algorithms import bubble_sort
from typing import List
def bubble_sort(a: List[int]):
    arr = a
    n = len(arr)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            yield arr