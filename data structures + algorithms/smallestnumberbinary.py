numbers = [0,1,3,4,5,6,7,8]

start = 0
end = len(numbers)-1
midpoint = (start+end)//2
while True:
    if numbers[midpoint] != midpoint:
        end = midpoint-1
        midpoint = (start+end)//2
    if numbers[midpoint] == midpoint:
        start = midpoint+1
        midpoint = (start+end)//2
    if start == end:
        missing = start
        print(f"{missing} is the smallest missing number")
        break