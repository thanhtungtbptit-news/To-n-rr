n,k = list(map(int,input().split()))
dp = [0] * k

dp[0] = 1
dp[1] = 1

for i in range(2,n+1):
    new_dp = [0] * k
    new_dp[0] = sum(dp)
    for j in range(1,k):
        new_dp[j] = dp[j-1]
    dp = new_dp
print(sum(dp))
