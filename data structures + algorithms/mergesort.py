list = [4,1,6,21,9,29]

start = 0
end = 5

def combine(start,midpoint,end,list):
    list1 = []
    pointer1 = start
    pointer2 = midpoint+1
    while pointer1 <= midpoint or pointer2 <= end:
        if list[pointer1] < list[pointer2]:
            list1.append(list[pointer1])
            pointer1 += 1
        else:
            list1.append(list[pointer2])
            pointer2 += 1
    while pointer2 != end:
        list1.append(list[pointer2])
        pointer2 += 1
    while pointer1 != midpoint:
        list1.append(list[pointer1])
        pointer1 += 1
    print(list1)
    s = 0
    #for x in range(start,end):
    #    list[x] = list1[s]
    #    s += 1


def mergesort(start,end,list):
    if end > start:
        midpoint = (start+end)//2
        mergesort(start,midpoint,list)
        mergesort(midpoint+1,end,list)
        combine(start,midpoint,end,list)

mergesort(start,end,list)
print(list)