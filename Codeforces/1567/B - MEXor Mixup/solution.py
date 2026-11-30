import sys
input = sys.stdin.readline
 
MAX_A = 300000
pxor = [0] * (MAX_A + 1)
for i in range(1, MAX_A + 1):
    pxor[i] = pxor[i - 1] ^ i
 
t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    
    x = pxor[a - 1]
    
    if x == b:
        print(a)
    elif (x ^ b) != a:
        print(a + 1)
    else:
        print(a + 2)