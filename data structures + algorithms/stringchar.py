def char(string):
    if string == "":
        return 0
    else:
        return 1 + char(string[1:])

string = input("enter anything: ")
num = char(string)
print(f"the number of characters in {string} is {num}")