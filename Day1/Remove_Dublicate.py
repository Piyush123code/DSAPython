arr = [1, 2, 2, 3, 4, 4]

new_arr = []

for i in arr:
    duplicate = 0

    for j in new_arr:
        if i == j:
            duplicate = 1
            break

    if duplicate == 0:
        new_arr.append(i)

print(new_arr)