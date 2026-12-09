import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    if a[0] != n and a[-1] != n:
        print(-1)
    else:
        print(*a[::-1])