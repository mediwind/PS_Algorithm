import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    ans1 = 1 if a < c else -1
    ans2 = b if c < a * b else -1
    print(ans1, ans2)