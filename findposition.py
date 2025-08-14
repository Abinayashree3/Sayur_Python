#if the input is 54 and the position is 5 then it prints invalid bcoz there is only 2 chars but pos is 5

def findposition(num,n):

    new_string = str(num)

    len_name = len(new_string)

    if len_name >= n:

        iteration = 1

        for i in range(n):

            rem = num % 10

            num = num // 10

            if iteration == n:

                print(f"{rem}")

                break

            iteration += 1

    else:

        print("Invalid position") 

num = int(input("Enter number:"))

n = int(input("Enter the position:"))

findposition(num,n)