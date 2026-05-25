arr = [10, 20, 5, 99, 50]

largest = arr[0]
second = arr[0]

for i in arr:
    if i > largest:
        second = largest
        largest = i

    elif i > second and i != largest:
        second = i

print("Second Largest =", second)