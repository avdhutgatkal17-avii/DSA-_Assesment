# Bubble Sort and Binary Search Program

# Function for Bubble Sort
def bubble_sort(arr):

    n = len(arr)

    # Compare adjacent elements
    for i in range(n):

        for j in range(0, n-i-1):

            # Swap if first element is greater
            if arr[j] > arr[j+1]:

                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp

    return arr


# Function for Binary Search
def binary_search(arr, key):

    low = 0
    high = len(arr) - 1

    # Repeat until search space is available
    while low <= high:

        # Find middle position
        mid = (low + high) // 2

        # Check if element is found
        if arr[mid] == key:
            return mid

        # Search right half
        elif arr[mid] < key:
            low = mid + 1

        # Search left half
        else:
            high = mid - 1

    # Element not found
    return -1


# Main program
n = int(input("Enter number of elements: "))

arr = []

# Accept array elements
for i in range(n):

    value = int(input("Enter element: "))
    arr.append(value)

print("Original Array:", arr)

# Perform Bubble Sort
bubble_sort(arr)

print("Sorted Array:", arr)

# Accept element to search
key = int(input("Enter element to search: "))

# Perform Binary Search
result = binary_search(arr, key)

if result != -1:

    print("Element found at index:", result)

else:

    print("Element not found")
