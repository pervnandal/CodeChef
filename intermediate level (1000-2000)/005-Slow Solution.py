def slow_solution(max_t: int, max_n: int, sum_n: int):
    # bucket_count:int = 0
    # coins_per_bucket: list[int]=[]
    # while bucket_count<max_t and sum_n>0:
    #     bucket_count+=1
    #     coins = max_n if sum_n>max_n else sum_n
    #     coins_per_bucket.append(coins**2)
    #     sum_n=sum_n-coins

    ## A New and the best approach - UPDATE: got error, need fixing
    bucket_count: int = sum_n // max_n if (sum_n // max_n) <= max_t else max_t
    remaining_coins: int = sum_n % max_n
    coins_per_bucket: list[int] = []

    print(f"Remaining_coins: {remaining_coins}")
    if bucket_count:
        coins_per_bucket = [max_n**2] * bucket_count
    if remaining_coins:
        coins_per_bucket.append(remaining_coins**2)

    return sum(coins_per_bucket)


cases = int(input())
for case in range(cases):
    max_t, max_n, sum_n = list(map(int, input().split()))
    print(slow_solution(max_t, max_n, sum_n))
