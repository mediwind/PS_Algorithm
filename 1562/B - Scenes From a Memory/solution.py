import sys
input = sys.stdin.readline
 
is_prime = [True] * 100
is_prime[0] = False
is_prime[1] = False
for i in range(2, 10):
    if is_prime[i]:
        for j in range(i * i, 100, i):
            is_prime[j] = False
 
t = int(input())
for _ in range(t):
    k = int(input())
    n = input().strip()
    
    found = False
    for ch in n:
        if not is_prime[int(ch)]:
            print(1)
            print(ch)
            found = True
            break
            
    if found:
        continue
        
    for i in range(k):
        for j in range(i + 1, k):
            num = int(n[i] + n[j])
            if not is_prime[num]:
                print(2)
                print(num)
                found = True
                break
        if found:
            break