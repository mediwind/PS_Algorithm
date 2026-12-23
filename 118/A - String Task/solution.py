import sys
input = sys.stdin.readline
 
s = input().strip().lower()
 
vowels = {'a', 'e', 'i', 'o', 'u', 'y'}
 
res = []
for ch in s:
    if ch not in vowels:
        res.append('.' + ch)
 
print("".join(res))