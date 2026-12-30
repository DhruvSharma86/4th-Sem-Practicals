len = int(input("Enter number of elements in the list: "))
nos = [] print("Enter the elements: ")
for i in range(len):
    num = float(input("Element: "))
    nos.append(num)
avg = sum(nos) / len
print("Average of the list numbers is: ", round(avg, 3)) 