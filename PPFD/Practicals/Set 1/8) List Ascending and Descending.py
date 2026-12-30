n = 5 
lst = [] 
for _ in range(n): 
num = int(input("Enter a number: ")) 
lst.append(num) 
print(f"Original list: {lst}") 
lst.sort() 
print(f"Sorted list in ascending order: {lst}") 
lst.sort(reverse=True) 
print(f"Sorted list in descending order: {lst}") 