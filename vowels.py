# vowel

user_str = input("Enter the string:")

vowels = ['a','e','i','o','u']

count = 0

new_user_str = user_str.lower()

for i in user_str.lower():

    if i in vowels:

        count = count + 1

        print(count)