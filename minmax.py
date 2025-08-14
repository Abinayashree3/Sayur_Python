# maximum and minimum values in a list

user_list = [-10,0,5,12,3]

min = 0
       
max = 0

for i in user_list:

    if max >= i:

        max = max

    else:

        max = i

    if min <= i:

        min = min

    else:

        min = i 

print(f"minimum = {min}")

print(f"maximum = {max}")