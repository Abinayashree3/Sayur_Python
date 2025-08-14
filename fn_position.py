#Find the given number's position and find the value of the given number is valid or not

def position(num,n):

    string = str(num)

    len_name = len(string)

    if len_name >= n:

        iteration = 1
        
        for i in range(n):

            rem = num % 10

            num = num // 10

            if iteration == n:

                print(rem)

                break

            iteration = i+1

    else:

        print("Invalid position") 

num = int(input("Enter the number:"))

n = int(input("Enter the position:"))

position(num,n)

