def add_one_or_three(N: int, M: int):
    if N <= M <= 3*N and (M - N) % 2 == 0:
        return ("YES")
    else:
        return ("NO")

for case in range(int(input())):
    N, M= list(map(int, input().split()))
    print(add_one_or_three(N, M))