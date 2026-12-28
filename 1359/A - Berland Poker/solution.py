import sys
input = sys.stdin.readline
 
t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())
    cards = n // k
    first = min(m, cards)
    rem = m - first
    second = (rem + (k - 2)) // (k - 1)
    print(first - second)