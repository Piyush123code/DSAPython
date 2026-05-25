a = [1,2,3,4,5,6]
min = 100
for i in range(len(a)):
    if min > a[i]:
        min = a[i]
print(min)