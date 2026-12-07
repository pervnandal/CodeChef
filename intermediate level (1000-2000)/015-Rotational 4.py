# Best apprach
def rotate_and_4(n: int, s: str) -> int:
    count = 0
    for i in range(0, n):
        adjacent = s[i] + s[(i + 1) % n]
        if int(adjacent) % 4 == 0:
            count += 1
    return count


for case in range(int(input())):
    n: int = int(input())
    s: str = input()
    print(rotate_and_4(n, s))

# Another approach
# def rotate_and_4(n: int, s: str) -> int:
#     count=0
#     for i in range(n):
#         shifted = s[i:]+s[:i]
#         if int(shifted[n-2:])%4==0:
#             count+=1
#     return count


# for case in range(int(input())):
#     n: int = int(input())
#     s: str = input()
#     print(rotate_and_4(n, s))