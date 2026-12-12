n = int(input())
A = ''.join(input().split())
B = ''.join(input().split())

res = []
for i in range(n):
    if A[i] == "1" or B[i] == "1":
        res.append(i+1)

print(len(res))
if res:
    print(*res)


