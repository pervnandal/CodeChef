
def easy_word():
    length,string = list(map(str, input().split()))
    # length = int(input())
    # string = input()
    count = 0
    
    if int(length)<4:
        return "yes"

    for char in string: 
        if char.lower() not in ['a','e','i','o','u'] and count<4:
            count+=1 
            if count==4:
                return "no"
        else:
            count=0
    return "yes"

a=int(input())
for i in range(a):
    print(easy_word())