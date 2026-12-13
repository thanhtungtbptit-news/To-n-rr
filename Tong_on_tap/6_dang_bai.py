# #Sinh nhị phân
# n = int(input())
# a = list(map(int,input().split()))

# i = n -1
# while i >= 0 and a[i] == 1:
#     a[i] = 0
#     i -= 1
# if i < 0:
#     print(0)
# else:
#     a[i] = 1
#     print(*a)

# # Sinh tổ hợp
# n,k = map(int,input().split())
# a = list(map(int,input().split()))

# i = k-1
# while i >= 0 and a[i] == n-k+i+1:  # while i > 0 and a[i] == a[i-1] + 1:
#     i -= 1
# if i < 0: # i == 0 and a[0] == 1:
#     print(0)
# else:
#     a[i] += 1 # a[i] -= 1
#     for j in range(1+i,k):
#         a[j] = a[j-1]+1  # a[j] = n-k+j+1
#     print(*a)

# Sinh hoán vị
n = int(input())
a = list(map(int,input().split()))

i = n-2
while i >= 0 and a[i] > a[i+1]:  #  <
    i -= 1
if i < 0:
    print(0)
else:
    j = n - 1
    while a[j] < a[i]: # >
        j -= 1    
    a[i],a[j] = a[j],a[i]
    a[i+1:] = reversed(a[i+1:])
    print(*a)



