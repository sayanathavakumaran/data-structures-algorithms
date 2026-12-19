list = [4,1,6,21,9,29]

start = 0
end = 5

def combine(start,midpoint,end,list):
    list1 = []
    


def mergesort(start,end,list):
    if end > start:
        midpoint = (start+end)//2
        mergesort(start,midpoint,list)
        mergesort(midpoint+1,end,list)
        combine()