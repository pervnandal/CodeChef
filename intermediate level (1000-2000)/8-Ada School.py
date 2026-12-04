def bench_shift(N: int, M: int):
    if (N*M) % 2 == 0:
        return ("YES")
    else:
        return ("NO")

for case in range(int(input())):
    N, M= list(map(int, input().split()))
    print(bench_shift(N, M))