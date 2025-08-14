avg_mark=int(input('Enter your average marks in all the semesters:'))

arrears=int(input('Enter your number of arrears:'))

if avg_mark >= 75 and arrears == 0:

    print('First class with distinction')

elif avg_mark >= 60:

    print('First class')

elif avg_mark >= 50:

    print('Second class')

else:

    print('Third class')        