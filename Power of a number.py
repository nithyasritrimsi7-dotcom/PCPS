#Recursive
def power_rec(base, exp):
    if exp == 0:
        return 1
    return base * power_rec(base, exp - 1)

base = int(input())
exp = int(input())
print(power_rec(base, exp))

#Iterative
base = int(input())
exp = int(input())
result = 1
for i in range(exp):
    result *= base
print(result)