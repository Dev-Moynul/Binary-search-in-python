# Binary Search in Python

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2   # middle index

        if arr[mid] == target:
            return mid           # found

        elif arr[mid] < target:
            low = mid + 1        # search right side

        else:
            high = mid - 1       # search left side

    return -1                    # not found


# User Input
arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter number to search: "))

result = binary_search(arr, target)

if result != -1:
    print("Found at index:", result)
else:
    print("Not Found")