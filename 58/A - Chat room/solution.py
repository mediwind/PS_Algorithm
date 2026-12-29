import sys
input = sys.stdin.readline
 
s = input().strip()
hello = "hello"
idx = 0
 
for c in s:
    if c == hello[idx]:
        idx += 1
        if idx == len(hello):
            break
 
if idx == len(hello):
    print("YES")
else:
    print("NO")