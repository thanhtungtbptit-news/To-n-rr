n,k = map(int,input().split())
a = list(map(int,input().split()))

i = k - 1
while i > 0 and a[i] == a[i-1] + 1:
    i -= 1
if i == 0 and a[0] == 1:
    print(0)
else:
    a[i] -= 1
    for j in range(i+1,k):
        a[j] = n - k + j + 1
    print(*a)

# n = 5
# k = 3
# 1 2 5

# tổ hợp xuôi
# n,k = map(int,input().split())
# a = list(map(int,input().split()))

# i = k - 1
# while i > 0 and a[i] == n-k+i+1:
#     i -= 1
# if i == 0:
#     print(0)
# else:
#     a[i] += 1
#     for j in range(1+i,k):
#         a[j] = a[j-1]+1
#     print(*a)