a, b, c = map(float, input().split())

if c == 0:
    print(1)
elif a == 0:
    if b * c < 0:
        print(1)
    else:
        print(0)
else:
    d = b**2 - 4 * a * c
    if d >= 0 and (a * b < 0 or a * c < 0):
        print(1)
    else:
        print(0)