def palindrome(n):
    l = list(n)
    front = 0
    rare = len(l) - 1
    while front < rare:
        if l[front] != l[rare]:
            return False
        front += 1
        rare -= 1
    return True

n = input('Enter a value: ')
if palindrome(n):
    print("Palindrome")
else:
    print("No Plaindrome")