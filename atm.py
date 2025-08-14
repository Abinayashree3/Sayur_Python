# ATM using while loop

cash_in_machine = 100000

pin = 1234

is_valid_pin = False

while cash_in_machine > 0:

    pin_attempt = 0

    while pin_attempt < is_valid_pin:

       user_pin = int(input("Enter 4 digit number:"))

       if user_pin == pin:

        is_valid_pin = True
           
        cash_needed = int(input("How much do you want?")) 

        if cash_needed <= cash_in_machine:

         print("Transaction successful,collect your cash")

         cash_in_machine -= cash_needed

        else:

          print("Not enough cash in the machine") 

        break
       
       else :

         print("Wrong pin")

         is_valid_pin = False

    if is_valid_pin == False:       

     print("Transaction failed,Exceeded maximum pin attempts")     

print("Machine out of service")
