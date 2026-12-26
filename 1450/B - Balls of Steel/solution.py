import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    balls = [tuple(map(int, input().split())) for _ in range(n)]
 
    ans = -1
    for i in range(n):
        xi, yi = balls[i]
        can_gather = True
        for j in range(n):
            xj, yj = balls[j]
            if abs(xi - xj) + abs(yi - yj) > k:
                can_gather = False
                break
        if can_gather:
            ans = 1
            break
 
    print(ans)