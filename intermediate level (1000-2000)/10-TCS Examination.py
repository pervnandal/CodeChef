# Better approach at the bottom
# for case in range(int(input())):
#     winner=""
#     d_dsa, d_toc, d_dm = list(map(int, input().split()))
#     s_dsa, s_toc, s_dm = list(map(int, input().split()))

#     d_total = d_dsa + d_toc + d_dm
#     s_total = s_dsa + s_toc + s_dm

#     if d_total==s_total:
#         if d_dsa==s_dsa:
#             if d_toc==s_toc:
#                 print("tie")
#             else:
#                 winner = "dragon" if d_toc>s_toc else "sloth"
#         else:
#             winner = "dragon" if d_dsa>s_dsa else "sloth"
#     else:
#         winner = "dragon" if d_total>s_total else "sloth"
#     print(winner)


# Better approach
for case in range(int(input())):
    d_dsa, d_toc, d_dm = list(map(int, input().split()))
    s_dsa, s_toc, s_dm = list(map(int, input().split()))

    d_total = d_dsa + d_toc + d_dm
    s_total = s_dsa + s_toc + s_dm

    if d_total > s_total:
        print("dragon")
    elif d_total < s_total:
        print("sloth")
    elif (d_total == s_total and d_dsa > s_dsa) or (
        d_total == s_total and d_dsa == s_dsa and d_toc > s_toc
    ):
        print("dragon")
    elif (d_total == s_total and d_dsa < s_dsa) or (
        d_total == s_total and d_dsa == s_dsa and d_toc < s_toc
    ):
        print("sloth")
    else:
        print("tie")