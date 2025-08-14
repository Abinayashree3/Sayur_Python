m1 =int(input("Enter your m1 marks:"))

m2 =int(input("Enter your m2 marks:"))

m3 =int(input("Enter your m3 marks:"))

if m1 ==100 or m2 ==100 or m3 ==100:

    print("A grade")

elif m1 >=90 or m2 >=90 or m3 >=90:

    print("B grade")

elif m1 >=60 or m2 >=60 or m3 >=60:

    print("C grade")

elif m1 <=50 and m2 <=50 and m3 <=50:

    print("F grade")

else:

    print("D grade")                