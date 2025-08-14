#Using While loop find the even and odd numbers and also find sum of even and odd numbers.

num = [3,3,4,4,5]

even_count = 0

odd_count = 0

sum_even = 0

sum_odd = 0

i = 0

while i<len(num):

    if num[i] % 2 == 0:

        even_count += 1

        sum_even += num[i]

    else:

        odd_count += 1

        sum_odd += num[i]

    i += 1

print(f"Even count:{even_count}")

print(f"odd count:{odd_count}")

print(f"Sum of even count:{sum_even}")

print(f"Sum of odd count:{sum_odd}")