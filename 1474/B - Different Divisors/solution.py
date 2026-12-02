import sys
input = sys.stdin.readline
 
MAX = 30000
is_prime = [1 for _ in range(MAX + 1)]
is_prime[0] = 0
is_prime[1] = 0
 
for i in range(2, int(MAX ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i * i, MAX + 1, i):
            is_prime[j] = 0
 
t = int(input())
for _ in range(t):
    d = int(input())
    
    p = 1 + d
    while not is_prime[p]:
        p += 1
    
    q = p + d
    while not is_prime[q]:
        q += 1
    
    print(p * q)