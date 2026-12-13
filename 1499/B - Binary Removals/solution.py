import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    s = input().strip()
    
    first_11 = s.find("11")
    last_00 = s.rfind("00")
    
    if first_11 != -1 and last_00 != -1 and first_11 < last_00:
        print("NO")
    else:
        print("YES")