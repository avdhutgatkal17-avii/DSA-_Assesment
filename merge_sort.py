# Merge Sort Program

def merge_sort(arr):

    # Check if array has more than one element
    if len(arr) > 1:

        # Find middle position
        mid = len(arr) // 2

        # Divide array into two halves
        left = arr[:mid]
        right = arr[mid:]

        # Recursively sort both halves
        merge_sort(left)
        merge_sort(right)

        i = 0
        j = 0
        k = 0

        # Compare and merge elements
        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1

            else:
                arr[k] = right[j]
                j += 1

            k += 1

        # Copy remaining elements from left
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy remaining elements from right
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


# Main program
arr = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", arr)

merge_sort(arr)

print("Sorted Array:", arr)
