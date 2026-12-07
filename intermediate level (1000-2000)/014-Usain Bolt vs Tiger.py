from math import sqrt


def race(finish: int, dist_to_bolt: int, t_acc: int, b_speed: int) -> str:
    tiger_distance: int = finish + dist_to_bolt

    bolt_time: float = finish / b_speed

    tiger_time: float = sqrt((2 * tiger_distance) / t_acc)

    winner: str = "Bolt" if bolt_time < tiger_time else "Tiger"
    return winner


for case in range(int(input())):
    finish, dist_to_bolt, t_acc, b_speed = list(map(int, input().split()))
    print(race(finish, dist_to_bolt, t_acc, b_speed))
