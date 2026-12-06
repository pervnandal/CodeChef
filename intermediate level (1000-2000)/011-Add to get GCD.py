from math import gcd
def get_gcd(x:int, y:int):
    if gcd(x,y)>1:
        return 0
    if gcd(x+1,y)>1 or gcd(x,y+1)>1:
        return 1
    else:
        return 2

for case in range(int(input())):
    x,y = list(map(int, input().split()))
    print(get_gcd(x,y))