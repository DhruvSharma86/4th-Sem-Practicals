import random
n = int(input('Enter a value: '))
l = []
while n > 0:
    l.append(random.randint(-n*n*n, n*n*n))
    n -= 1
print(f"Original List :\n {l}")
l.sort()
print(f"Sorted Ascending List :\n{l}")
l.sort(reverse = True)
print(f"Sorted Decending List :\n{l}")