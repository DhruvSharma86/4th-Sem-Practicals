def area(l,b):
    return l * b

def parameter(l,b):
    return 2 * (l+b)

l = float(input('Enter the length of rectangle : '))
b = float(input('Enter the width of rectangle : '))

print(f"The area of rectangle = {area(l,b)}")
print(f"The parameter of rectangle = {parameter(l,b)}")