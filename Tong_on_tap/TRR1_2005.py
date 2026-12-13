n = int(input())

t=0
while n > (t+1) ** 2:
    t += 1
    n -= t*t
print(t)

# n: Số ô vuông đơn vị còn lại trong tay bạn.
# t: Số lượng hình vuông đã ghép xong (đồng thời cũng là cạnh của hình vuông lớn nhất vừa ghép).