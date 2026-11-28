list = list(range(1,20))
number = int(input("enter a square number: "))

start = 0
end = len(list)-1
midpoint = (start+end)//2
while start <= end:
    if list[midpoint]**2 == number:
        print(f"the square root of {number} is {list[midpoint]}")
        break
    elif list[midpoint]**2 < number:
        start = midpoint+1
        midpoint = (start+end)//2
    elif list[midpoint]**2 > number:
        end = midpoint-1
        midpoint = (start+end)//2
else:
    print(f"the square root of {number} is not in the list")
