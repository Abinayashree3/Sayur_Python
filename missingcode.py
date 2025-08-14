mark1= int(input("Enter mark1:"))

mark2= int(input("Enter mark2:"))

mark3= int(input("Enter mark3:"))

if mark1==100 or mark2==100 or mark3==100:
    
    print("Grade A")

elif mark1>=90 or mark2>=90 or mark3>=90:

    print("Grade B")

elif mark1>=60 or mark2>=60 or mark3>=60:

    print("Grade C")

elif mark1<50 and mark2<50 and mark3<50:

    print("Grade F")

else:

    print("Grade D")            