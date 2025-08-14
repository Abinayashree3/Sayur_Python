#Removing spaces in string

user_string = input("Enter any string:")

result_string = ""

i = 0

while i < len(user_string):

    if user_string[i] != " ":

        result_string += user_string[i]

    i += 1
    
print(result_string)            