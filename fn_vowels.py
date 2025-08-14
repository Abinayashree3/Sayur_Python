#Find the given string is vowel or not and also find its position

def vowels(name,n):

    vowels = ['a','e','i','o','u']

    m = n*(-1)

    ans = name[m]

    print(ans)

    if ans in vowels:

        return True
    
    else:

        return False
    
name = input("Enter the string:")

n = int(input("Enter the position:"))

ans = vowels(name,n)

if ans == True:

    print("It is a Vowel")

else:

    print("It is not a Vowel")    