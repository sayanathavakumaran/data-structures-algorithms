def dec(num):
    if num == 1:
        print(1)
    else:
        print(num)
        dec(num-1)

num = int(input("enter a number: "))
dec(num)