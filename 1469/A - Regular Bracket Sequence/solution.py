import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    s = input().strip()
    
    if len(s) % 2 == 0 and s[0] != ')' and s[-1] != '(':
        print("YES")
    else:
        print("NO")