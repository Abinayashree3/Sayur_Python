user = "myname@sayur.com"

pwd = "mnamesay123"

list = ['.com','.org','.tech']

if ("@"in user) and (user.endswith(list)):

    print("Valid")

else:

    print("Not valid")

user.split("@")

name_part = user[0]

company = user[1]

company.split(".")

company_part = company[0]

password = name_part[0]+name_part[2]+name_part[-3:]+company_part[0:3]

if (password == pwd[:-3]):

    print("Valid password")

else:

    print("Not a valid password")    