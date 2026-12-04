def make_blue_blew(L: int, B: int, X: int):
    count=0
    for i in range(3):
        if L*B <= X*X:
            return count
        if L>=B:
            L=1 
        else:
            B=1
        count+=1
    


for case in range(int(input())):
    L, B, X= list(map(int, input().split()))
    print(make_blue_blew(L, B, X))