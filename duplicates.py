# removing duplicates from the list

fruits = ['apple','banana','apple','orange']

new_fruits = []

for fruit in fruits:

    if fruit not in new_fruits:

        new_fruits.append(fruit)

        print(fruit)   