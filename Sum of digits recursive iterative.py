#Recursive:
def sum_rec(n):
    if n == 0:
        return 0
    return n % 10 + sum_rec(n // 10)

n = int(input())
print(sum_rec(n))

#Iterative
n = int(input())
s = 0
while n > 0:
    s += n % 10
    n //= 10
print(s)