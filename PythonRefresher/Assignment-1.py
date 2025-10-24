"""
- You have $50
- You buy an item that is $15
- With tax of 3%
- Print how much money you have left
"""

money = 50
item = 15
tax = .03

money_left = money - item - (item * tax)
print(money_left)


# If we do this the answer will show same
print(50 - 15 - (15 * .03))