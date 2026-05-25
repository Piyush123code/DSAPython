arr = [1, 2, 3, 2, 4, 5, 1]

duplicates = []

for i in range(len(arr)):
    count = 0

    for j in range(len(arr)):
        if arr[i] == arr[j]:
            count += 1

    already = 0

    for k in duplicates:
        if k == arr[i]:
            already = 1

    if count > 1 and already == 0:
        duplicates.append(arr[i])

print(duplicates)