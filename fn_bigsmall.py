#Find the largest and smallest number that stored in the given list using function()

def largest_smallest(numbers):

    largest =  numbers[0]

    smallest = numbers[0]

    for num in numbers:

        if num > largest:

            largest = num

        elif num < smallest:

            smallest = num

    return largest,smallest

num = [5,77,89,2,49,10] 

Largest,Smallest = largest_smallest(num)

print ("Largest:",Largest)

print ("Smallest:",Smallest)