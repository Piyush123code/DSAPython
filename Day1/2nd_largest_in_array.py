def find_second_largest(arr):
    # If the array has fewer than 2 elements, a 2nd largest doesn't exist
    if len(arr) < 2:
        return None

    # Initialize both to negative infinity
    largest = second_largest = float('-inf')

    for num in arr:
        # Case 1: Found a new highest number
        if num > largest:
            second_largest = largest  # Old largest becomes 2nd largest
            largest = num  # Update largest

        # Case 2: Found a number between largest and second_largest
        elif num > second_largest and num != largest:
            second_largest = num

    # If second_largest was never updated (e.g., all elements were identical)
    if second_largest == float('-inf'):
        return None

    return second_largest


# Test the function
a = [12, 35, 1, 10, 34, 1]
print(find_second_largest(a))  # Output: 34