import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    r, g, b, w = map(int, input().split())
    odd = (r % 2) + (g % 2) + (b % 2) + (w % 2)
 
    if odd <= 1:
        print("Yes")
    elif odd >= 3 and r > 0 and g > 0 and b > 0:
        print("Yes")
    else:
        print("No")