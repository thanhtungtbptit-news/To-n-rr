n,t = list(map(int,input().split()))

def next_bits_string(X,n):
    i = n-1
    while i >= 0 and X[i] == 1:
        X[i] = 0
        i -= 1
    if i >=0 :
        X[i] = 1
        return True
    return False

X=list(map(int,input().split()))
for i in range(t):
    if not next_bits_string(X,n):
        print(0)
        break
    print(*X)


