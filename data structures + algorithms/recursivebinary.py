list = [1,4,6,7,9,21,29]

num = int(input("which number do you want to find? "))
start = 0
end = len(list)-1
midpoint = (start+end)//2

def find(start,end,midpoint,num):
    if start > end:
        print(f"{num} is not found in the list")
    else:
        if list[midpoint] == num:
            print(f"{num} is in position {midpoint+1} of the list")
        elif list[midpoint] < num:
            start = midpoint + 1
            midpoint = (start+end)//2
            find(start,end,midpoint,num)
        elif list[midpoint] > num:
            end = midpoint - 1
            midpoint = (start+end)//2
            find(start,end,midpoint,num)
            
find(start,end,midpoint,num)