import sys
from collections import deque
 
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
    
    dq = deque()
    for x in p:
        if not dq or x < dq[0]:
            dq.appendleft(x)
        else:
            dq.append(x)
            
    print(*dq)