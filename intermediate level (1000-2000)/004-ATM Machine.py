def atm_machine(N: int, K: int, A: list[int]) -> str:
    result: list[str] = ["0"] * N
    for i in range(N):
        if K != 0 and K - A[i] >= 0:
            K = K - A[i]
            result[i] = "1"

    return "".join(result)


cases = int(input())
for case in range(cases):
    N, K = list(map(int, input().split()))
    A = list(map(int, input().split()))
    print(atm_machine(N, K, A))
