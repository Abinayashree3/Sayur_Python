#Replace all the old character to new character 

string = input("Enter a string:")

old_str = input("Enter a character to replace:")

new_str = input("Enter the replacement character:")

result = ""

i = 0

while i < len(string):

    if string[i] == old_str:

        result += new_str

    else:

        result += string[i]

    i += 1

print("Modified string:",result)            