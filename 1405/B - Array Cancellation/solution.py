import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    pos = 0
    for x in map(int, input().split()):
        pos = max(0, pos + x)
    print(pos)