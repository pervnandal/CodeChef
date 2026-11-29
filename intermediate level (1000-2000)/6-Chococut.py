def choco(N: int, M: int, K: int):
    total: int = N * M
    if K == 0:
        return total
    n_side: int = (K // N + 1) * N if K%N!=0 else (K//N)* N
    m_side: int = (K // M + 1) * M if K%M!=0 else (K//M)* M
    share: int = n_side if n_side < m_side else m_side
    return total - share


for case in range(int(input())):
    N, M, K = list(map(int, input().split()))
    print(choco(N, M, K))
