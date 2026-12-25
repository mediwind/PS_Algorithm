import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
 
    print(2)
 
    cur = n
    for i in range(n - 1, 0, -1):
        print(cur, i)
        cur = (cur + i + 1) // 2