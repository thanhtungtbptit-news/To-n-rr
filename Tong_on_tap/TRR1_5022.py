# n,k = map(int,input().split())
# a = [0] * n


# while True:
#     accept = True
#     for j in range(n-1):
#        if  a[j] == 1 and a[j+1] == a[j]:
#            accept = False
#            break
#     if accept:
#         print(*a)

#     i = n-1
#     while i >= 0 and a[i] == 1:
#         a[i] = 0
#         i -= 1
#     if i < 0:
#         break
#     else:
#         a[i] = 1

import math 
n, k = map(int,input().split())
if k < 0 and k > n:
    print(0)
else:
    print(2**n - math.comb(n,k) + 1)