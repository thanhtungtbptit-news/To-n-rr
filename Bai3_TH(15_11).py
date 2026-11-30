n = int(input())
c = [list(map(int, input().split())) for _ in range(n)]

used = [False] * n
x = [0] * n
best_x = [0] * n
best = float('inf')

def greedy():
    used_g = [False] * n
    ans = [0] * n
    total = 0

    for i in range(n):
        mn = float('inf')
        pos = -1

        for j in range(n):
            if not used_g[j] and c[i][j] < mn:
                mn = c[i][j]
                pos = j

        ans[i] = pos
        used_g[pos] = True
        total += mn

    return total, ans


best, best_x = greedy()


def branch(k, cost):
    global best, best_x
    if k == n:
        if cost < best:
            best = cost
            best_x = x[:]
        return

    # Tinh can duoi
    lower = cost

    for i in range(k, n):
        mn = float('inf')

        for j in range(n):
            if not used[j]:
                mn = min(mn, c[i][j])

        lower += mn

    if lower >= best:
        return
    
    candidates = sorted(
        [j for j in range(n) if not used[j]],
        key=lambda j: c[k][j]
    )

    for j in candidates:
        new_cost = cost + c[k][j]

        if new_cost >= best:
            continue

        used[j] = True
        x[k] = j

        branch(k + 1, new_cost)

        used[j] = False


branch(0, 0)

print(best)
print(*[j + 1 for j in best_x])