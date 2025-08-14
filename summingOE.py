#Summing of odd and even numbers

num = [1,2,3,4,5,6]

sum_even = 0

sum_odd = 0

for i in num:

   if i % 2 == 0:
      
      sum_even = sum_even + i

   else:

      sum_odd = sum_odd + i

print("sum of even num:",sum_even)

print("sum of odd num:",sum_odd)