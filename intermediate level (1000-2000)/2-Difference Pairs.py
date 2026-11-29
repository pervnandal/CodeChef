def hasPairWithDifference(A: list[int], N: int, B: int) -> int:
    for i in range(N-1):
        for j in range(i+1,N):            
            if abs(A[i]-A[j])==B:
                return 1
    
    return 0

cases = int(input())
for i in range(cases):
    N,B = list(map(int, input().split()))
    A = list(map(int, input().split()))
    hasPairWithDifference(A,N,B)