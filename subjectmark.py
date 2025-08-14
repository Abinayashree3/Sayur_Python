sub1 = int(input("Enter the sub1 mark:"))

sub2 = int(input("Enter the sub2 mark:"))

sub3 = int(input("Enter the sub3 mark:"))

if sub1>75 and sub2>75 or sub2>75 and sub3>75 or sub1>75 and sub3>75:

    print("Pass")

    if sub1>75:

        print("Sub1")

    elif sub2>75:

         print("Sub2")

    else:
    
         print("Sub3")

elif sub1>60 and sub2>60 and sub3>60:

     print("Pass")

elif sub1==100 or sub2==100 or sub3==100:

     print("Pass")

     if sub1==100:

          print("Sub1")

     elif sub2==100:

         print("Sub2")

     else:

         print("Sub3")

else:

      print("Fail")                                 
