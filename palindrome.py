#palindrome

user_string = 'racecar'

length = len(user_string) #calculating user_string length

center = length//2 # identifying center value

for i in range(center):

    first = user_string[i] # for taking first value

    last = first 

    if first != last: 

        print("False")

        break

print("True")