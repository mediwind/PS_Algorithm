import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    a = input().strip()
    b = input().strip()
    
    n = len(a)
    m = len(b)
    max_len = 0
    
    for i in range(n):
        for j in range(i + 1, n + 1):
            sub = a[i:j]
            if sub in b and len(sub) > max_len:
                max_len = len(sub)
                
    print(n + m - 2 * max_len)