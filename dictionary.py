#Create a list of your friends' names. The list should have at least 5 names.
friends = ["Aditya", "Rahul", "Priya", "Ananya", "Rohan"]

friends_tuples = []

for name in friends:
    friends_tuples.append((name, len(name)))

print(friends_tuples)


#Create two dictionaries, one for your expenses and one for your partner's expenses and run some commands.

my_expenses = {
    "Hotel": 1200,
    "Food": 800,
    "Transportation": 500,
    "Attractions": 300,
    "Miscellaneous": 200
}

partner_expenses = {
    "Hotel": 1000,
    "Food": 900,
    "Transportation": 600,
    "Attractions": 400,
    "Miscellaneous": 150
}

my_total = sum(my_expenses.values())
partner_total = sum(partner_expenses.values())

print("Your total expenses:", my_total)
print("Partner's total expenses:", partner_total)

if my_total > partner_total:
    print("I spent more money.")
elif partner_total > my_total:
    print("Your partner spent more money.")
else:
    print("Both spent the same amount.")

# Finding the category with the biggest difference
max_difference = 0
category_name = ""

for category in my_expenses:
    difference = abs(my_expenses[category] - partner_expenses[category])

    if difference > max_difference:
        max_difference = difference
        category_name = category

print("Biggest difference in:", category_name)
print("Difference:", max_difference)
