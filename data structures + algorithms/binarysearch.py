list = [0,1,2,3,4,5,6,7,8,9,10]

number = int(input("which number do you want to find? "))
start = 0
end = len(list)-1
midpoint = (start+end)//2

while True:
    if list[midpoint] == number:
        print(f"{number} is in position {midpoint} of the list")
        break
    elif list[midpoint] < number:
        start = midpoint + 1
        midpoint = (start+end)//2
    elif list[midpoint] > number:
        end = midpoint - 1
        midpoint = (start+end)//2
    if start == end:
        if list[start] != number:
            print(f"{number} is not found in the list")
            break