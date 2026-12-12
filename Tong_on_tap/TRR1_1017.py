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

#Tập A = {2, 5}, B = {1, 2} nên hợp của hai tập A và B là {1, 2, 5}.

