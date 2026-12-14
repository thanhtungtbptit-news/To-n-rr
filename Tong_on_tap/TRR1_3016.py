n,k = map(int,input().split())
a = list(map(int,input().split()))


for j in range(k):
    i = n-1
    while i >= 0 and a[i] == 0:
        a[i] = 1
        i -= 1
    if i < 0:
        print(0)
        break
    else:
        a[i] = 0
        print(*a)
