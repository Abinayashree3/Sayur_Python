choco_cost=100

cake_cost=300

budget = int(input("How much do you have?"))

avail_choco = int(input("How much choco are in stock?"))

avail_cake = int(input("How much cake are in stock?"))

money_spent =0

no_of_choco = budget//choco_cost

if avail_choco >= no_of_choco:

   money_spent = no_of_choco + avail_choco

   print(f"You can buy {no_of_choco} chocolate")

else:

   money_spent = avail_choco + choco_cost

   print(f"You can buy {avail_choco} chocolate")

no_of_cake = (budget - money_spent) //cake_cost

if avail_cake >= no_of_cake:
   
   money_spent = money_spent + (no_of_cake + cake_cost)

   print(f"You can buy {no_of_cake} cakes")

else:

   money_spent = money_spent + (avail_cake + cake_cost)

   print(f"You can buy {avail_cake} cakes")   