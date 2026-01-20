
# def srch(lst, target):
#     temp = lst.copy() 
#     i = 0
#     j = len(lst)
#     while i<=j:
#         mid = (int(len(temp))//2)
#         print(temp[mid])
#         if (temp[mid-1]) == target:
#             print(f'matched: {temp[mid]}')
#             break
#         elif temp[mid-1]>target:
#             j = mid-1
#             # temp = temp[i:j]
#             print(f'less than: {temp[i:j]}')
#             temp = temp[i:j]
#         elif temp[mid-1]<target:
#             i = mid
#             # temp = temp[i:j]
#             print(f'greater than: {temp[i:j+1]}')
#             temp = temp[i:j+1]
#         mid = 0


def better_srch(lst, target):
    i = 0
    j = len(lst)-1
    print(lst[i:j])
    while i<=j:
        mid = (i+j)//2
        print(lst[mid])
        if lst[mid]==target:
            print(f"{lst[mid]} found!")
            return lst[mid]
        elif lst[mid]>target:
            j = mid-1
            print(f"target {target} is less than {lst[mid]}: {lst[i:j]}")
        else:
            i = mid+1
            print(f"target {target} is more than {lst[mid]}: {lst[i:j+1]}")
    return "No such number in the list"

lst = [1,2,3,4,5,6,7,8,9,10]
num = 2
print(better_srch(lst, num))