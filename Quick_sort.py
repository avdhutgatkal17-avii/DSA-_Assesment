# Quick Sort Program

def quick_sort(arr):

    # Base condition
    if len(arr) <= 1:
        return arr

    # Select last element as pivot
    pivot = arr[-1]

    # Store elements smaller than pivot
    left = []

    # Store elements greater than pivot
    right = []

    # Compare each element with pivot
    for i in arr[:-1]:

        if i <= pivot:
            left.append(i)

        else:
            right.append(i)

    # Recursively sort left and right arrays
    return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
n = int(input("Enter number of elements: "))

arr = []

# Accept array elements
for i in range(n):
    value = int(input("Enter element: "))
    arr.append(value)

print("Original Array:", arr)

# Call quick sort function
sorted_arr = quick_sort(arr)

print("Sorted Array:", sorted_arr)
