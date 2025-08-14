marks = []

for i in range(5):
    
    marks.append(int(input("Enter the mark:")))
    
avg = sum(marks)/len(marks)

if avg >= 97:
    print("You are eligible for college 1,college 2,college 3")

elif avg >= 93:
    print("You are eligible for college 1,college 2")

elif avg >= 89:
    print("You are eligible for college 3")      

else:
    print("You are not enter into eligible critria")