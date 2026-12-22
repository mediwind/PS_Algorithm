import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
 
    ans = n * (n * n - 1) // 3
    print(ans)