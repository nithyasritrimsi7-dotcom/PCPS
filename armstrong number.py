n = int(input())
temp = n
power = len(str(n))
s = 0
while temp > 0:
    s += (temp % 10) ** power
    temp //= 10
if n == s:
    print("Armstrong")
else:
    print("Not Armstrong")