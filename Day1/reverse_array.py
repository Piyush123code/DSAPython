a = [1,2,3,4,5,6]
start=0
end=len(a)-1
while start<end:
    a[start], a[end] = a[end], a[start]
    start+=1
    end-=1
for i in range(len(a)):
    print(a[i])