units =int(input("Enter units consumed:"))
amount =0
if units <=100:
    amount =0
elif units <=200:
    amount =(units-100)*2.35
elif units <=400:
    amount =(100*2.35)+((units-200)*4.7)
elif units <=500:
    amount =(100*2.35)+(200*4.7)+(units-400)*6.3 
else:
    print("Invalid unit")      