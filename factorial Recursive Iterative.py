#Recursive:
def fact_rec(n):
    if n == 0 or n == 1:
        return 1
    return n * fact_rec(n - 1)

n = int(input())
print(fact_rec(n))

#Iterative
n = int(input())
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)