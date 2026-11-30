import sys

input_data = sys.stdin.read().split()

if len(input_data) >= 2:
    n = int(input_data[0])
    k = int(input_data[1])

    fixed = [0] * (n + 1)
    used = [False] * (n + 1)

    idx = 2
    for i in range(k):
        if idx + 1 >= len(input_data):
            break

        u = int(input_data[idx])
        v = int(input_data[idx+1])

        if 1 <= u <= n:
            fixed[u] = v
        if 1 <= v <= n:
            used[v] = True

        idx += 2

    res = [0] * (n + 1)

    def Try(step):
        if step > n:
            print(' '.join(map(str, res[1:])))
            return

        if fixed[step] != 0:
            res[step] = fixed[step]
            Try(step + 1)
        else:
            for j in range(1, n + 1):
                if not used[j]:
                    res[step] = j
                    used[j] = True
                    Try(step + 1)
                    used[j] = False

    Try(1)