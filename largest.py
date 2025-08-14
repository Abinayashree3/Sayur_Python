#Find the largest number in list

num_list = [88,56,2,90,890]

largest = 0

i = 1

while i < len(num_list):

    if num_list[i] > largest:

        largest = num_list[i]

    i += 1

print(largest)        