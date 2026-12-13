a,b,k,m = map(int,input().split())

t = 0
for i in range(a,b+1):
    if i%k ==0 or i%m == 0:
        t += 1
print(t)
