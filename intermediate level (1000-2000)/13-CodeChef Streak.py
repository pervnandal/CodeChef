t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    t -= 1

    current_streak: list[int] = [0, 0]
    max_streak: list[int] = [0, 0]
    for om in a:
        if om:
            current_streak[0] += 1
        else:
            if max_streak[0] < current_streak[0]:
                max_streak[0] = current_streak[0]
            current_streak[0] = 0
    if max_streak[0] < current_streak[0]:
        max_streak[0] = current_streak[0]

    for addy in b:
        if addy:
            current_streak[1] += 1
        else:
            if max_streak[1] < current_streak[1]:
                max_streak[1] = current_streak[1]
            current_streak[1] = 0
    if max_streak[1] < current_streak[1]:
        max_streak[1] = current_streak[1]

    if max_streak[1] > max_streak[0]:
        print("addy")
    elif max_streak[1] < max_streak[0]:
        print("om")
    else:
        print("draw")
