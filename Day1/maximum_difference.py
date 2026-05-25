arr = [2, 3, 10, 6, 4, 8, 1]

max_diff = arr[1] - arr[0]

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):

        diff = arr[j] - arr[i]

        if diff > max_diff:
            max_diff = diff

print("Maximum Difference =", max_diff)