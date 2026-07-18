# Luhn Algorithm for Credit Card Validation
sum_odd_digits = 0
sum_even_digits = 0
total = 0

# 1. Remove any '-' or ' '
card_number = input("Enter a credit card #: ")
card_number = card_number.replace("-", "").replace(" ", "")

# Reverse the card digits
card_number = card_number[::-1]

# 2. Add all digits in odd positions (1st, 3rd, 5th, etc.)
for x in card_number[::2]:
    sum_odd_digits += int(x)

# 3. Double even position digits. If result > 9, sum its digits.
for x in card_number[1::2]:
    x = int(x) * 2
    if x >= 10:
        sum_even_digits += (1 + (x % 10))
    else:
        sum_even_digits += x

# 4. Sum up total values
total = sum_odd_digits + sum_even_digits

# 5. Check modulo 10
if total % 10 == 0:
    print("VALID credit card!")
else:
    print("INVALID credit card.")