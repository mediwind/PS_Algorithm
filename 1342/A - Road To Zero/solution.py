import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    a, b = map(int, input().split())
 
    if x > y:
        x, y = y, x
 
    ans = (y - x) * a + x * min(b, 2 * a)
    print(ans)