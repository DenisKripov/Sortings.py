import random
import time
import sys
sys.setrecursionlimit(99999999) #Для рекурсий

def timer(sort_func):
    def wrapper(arr):
        funcName = str(sort_func).split("<function ")[1].split(" at ")[0]
        funcName = funcName[:1].upper() + funcName[1:]
        startTime = time.time()

        result = sort_func(arr)  # сохранить результат
        # ...

        fullTime = time.time() - startTime
        print(f"{funcName} end in ~{fullTime:.6f}s with len(array) = {len(arr)}")
        return result

    return wrapper



def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # Если левый дочерний элемент больше корня
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Если правый дочерний элемент больше текущего наибольшего
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Если наибольший элемент не корень
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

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

def find_smallest(arr):
    smallest = arr[0]
    smallest_index = 0

    for i in range(len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i

    return smallest_index


def selection_sort(arr):
    newArr = []
    copiedArr = list(arr)

    for i in range(len(copiedArr)):
        smallest = find_smallest(copiedArr)
        newArr.append(copiedArr.pop(smallest))

    return newArr

def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def quick_sort(arr):
    if len(arr) < 2:
        return arr

    else:
        pivot = arr[0]
        min_pivot = [i for i in arr[1:] if i <= pivot]

        max_pivot = [i for i in arr[1:] if i > pivot]

        return quick_sort(min_pivot) + [pivot] + quick_sort(max_pivot)


def generate_array(arr_type="int", size=100, sort_type="unsort"):
    if sort_type == "unsort":
        if arr_type == "int":
            arr = list(range(size))
            for i in range(len(arr)):
                arr[i] = random.randint(-1000, 1000)

        elif arr_type == "string":
            arr = [''] * size
            for i in range(len(arr)):
                for j in range(random.randint(1, 100)):
                    arr[i] += chr(random.randint(32, 127))

    elif sort_type == "firstHalfSort":
        if arr_type == "int":
            arr = list(range(size//2))
            halfArr = list(range(random.randint(0, size // 2 - 2), size // 2))

            for i in range(len(arr)):
                arr[i] = random.randint(-1000, 1000)

            arr = halfArr + arr


        elif arr_type == "string":
            arr = [''] * (size//2)
            halfArr = [''] * (size//2)

            for i in range(len(arr)):
                for j in range(random.randint(1, 100)):
                    arr[i] += chr(random.randint(32, 127))

            for i in range(len(halfArr)):
                halfArr[i] = " "

            arr = halfArr + arr

    elif sort_type == "firstHalfSortBack":

        if arr_type == "int":
            arr = list(range(size // 2))
            halfArr = list(range(random.randint(0, size//2-2), size//2))

            for i in range(len(arr)):
                arr[i] = random.randint(-1000, 1000)

            arr = halfArr[::-1] + arr


        elif arr_type == "string":
            arr = [''] * (size // 2)
            halfArr = [''] * (size // 2)

            for i in range(len(arr)):
                for j in range(random.randint(1, 100)):
                    arr[i] += chr(random.randint(32, 127))

            for i in range(len(halfArr)):
                halfArr[i] = " "

            arr = halfArr[::-1] + arr
        return

    elif sort_type == "secondHalfSort":
        if arr_type == "int":
            arr = list(range(size//2))
            halfArr = list(range(random.randint(0, size//2-1), size//2))
            for i in range(len(arr)):
                arr[i] = random.randint(-1000, 1000)

            arr = arr + halfArr


        elif arr_type == "string":
            arr = [''] * (size//2)
            halfArr = [''] * (size//2)

            for i in range(len(arr)):
                for j in range(random.randint(1, 100)):
                    arr[i] += chr(random.randint(32, 127))

            for i in range(len(halfArr)):
                halfArr[i] = " "

            arr = arr + halfArr
    elif sort_type == "secondHalfSortBack":
        if arr_type == "int":
            arr = list(range(size // 2))
            halfArr = list(range(size // 2, random.randint(size // 2 + 1, size)))

            for i in range(len(arr)):
                arr[i] = random.randint(-1000, 1000)

            arr = arr + halfArr[::-1]


        elif arr_type == "string":
            arr = [''] * (size // 2)
            halfArr = [''] * (size // 2)

            for i in range(len(arr)):
                for j in range(random.randint(1, 100)):
                    arr[i] += chr(random.randint(32, 127))

            for i in range(len(halfArr)):
                halfArr[i] = ""

            arr = arr + halfArr[::-1]

    return arr

@timer
def bubble(arr):
    return bubble_sort(arr)

@timer
def selection(arr):
    return selection_sort(arr)

@timer
def quick(arr):
    return quick_sort(arr)

@timer
def heap(arr):
    return heap_sort(arr)

@timer
def merge(arr):
    return merge_sort(arr)



def main():
        bubble(generate_array("int",100))
        bubble(generate_array("int", 1000))
        bubble(generate_array("int", 10000))
        print("\n")
        selection(generate_array("int", 100))
        selection(generate_array("int", 1000))
        selection(generate_array("int", 10000))
        print("\n")
        quick(generate_array("int", 100))
        quick(generate_array("int", 1000))
        quick(generate_array("int", 10000))
        print("\n")
        heap(generate_array("int", 100))
        heap(generate_array("int", 1000))
        heap(generate_array("int", 10000))
        print("\n")
        merge(generate_array("int", 100))
        merge(generate_array("int", 1000))
        merge(generate_array("int", 10000))

if __name__ == '__main__':
    main()
