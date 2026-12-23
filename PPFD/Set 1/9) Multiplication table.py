n = int(input("Enter the number : "))

def multiplicationTable(n):
    for i in range(1, 11):
        print(f"{n} times {i} = {n*i} ")

multiplicationTable(n)