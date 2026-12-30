#Approach 1
s = input("Enter a string: ") 
if(s == s[::-1]): 
print(f"{s} is palindrome.") 
else: 
print(f"{s} is not palindrome.") 

#Approach-2:
s = input("Enter a string: ")
def palindrome(s):
    for i in range(0, int(len(s)/2)):
        if(s[i] != s[len(s)-i-1]):
            return 0 
        else:
            return 1
r = palindrome(s)
if(r):
    print(f"{s} is palindrome.")
else: 
    print(f"{s} is not palindrome.") 