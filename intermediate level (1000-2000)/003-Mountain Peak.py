def next_higher_peak(heights: list[int]) -> list[int]:
    n=len(heights)
    result: list[int] = [-1]*n
    stack=[]
    
    for i,current_height in enumerate(heights):
        while stack and heights[stack[-1]]<current_height:
            prev_idx=stack.pop()
            result[prev_idx]=current_height
        
        stack.append(i)

    return result

# def next_higher_peak(heights):
#     n = len(heights)
#     result = [-1] * n
#     stack = []

#     for i in range(n - 1, -1, -1):
#         while stack and stack[-1] <= heights[i]:
#             stack.pop()

#         if stack:
#             result[i] = stack[-1]

#         stack.append(heights[i])

#     return result


print(next_higher_peak([6, 5, 3, 6]))
print(next_higher_peak([1, 2]))
print(next_higher_peak([4, 7, 3, 5, 2, 8, 6, 9]))
