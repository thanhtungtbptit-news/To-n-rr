# ##ko chứa k chữ số 0 liên tiếp
# ##n = 3, k = 2
# n,k = map(int,input().split())
# dp = [1]
# for i in range(1,n+1):
#     if i < k:
#         dp.append(dp[-1]*2)
#     else:
#         dp.append(sum(dp[i-k:i]))
# print(dp[n])

## chứa k chữ số 0 liên tiếp
n,k = map(int,input().split())
dp = [0]
for i in range(1,n+1):
    dp.append(dp[-1]*2 if i < k else sum(dp[i-k:1]))
print(2**n-dp[n])