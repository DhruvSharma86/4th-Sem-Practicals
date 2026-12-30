def area(l,b):
    return l * b

def parimeter(l,b):
    return 2 * (l+b)

l = float(input('Enter the length : '))
b = float(input('Enter the breadth : '))

print(f"The area of rectangle = {area(l,b)}")
print(f"The parameter of rectangle = {parimeter(l,b)}")