#For Loop

#Using a for loop, simulate rolling a sixsided die multiple times (at least 20 times).
import random
count_6 = 0
count_1 = 0
count_two6 = 0
previous_roll = 0

for i in range(20):
    roll = random.randint(1, 6)
    print("Roll:", roll)

    if roll == 6:
        count_6 += 1

    if roll == 1:
        count_1 += 1

    if roll == 6 and previous_roll == 6:
        count_two6 += 1

    previous_roll = roll

print("\nStatistics:")
print("Number of 6s:", count_6)
print("Number of 1s:", count_1)
print("Two 6s in a row:", count_two6)


#Write a program that: Asks you to perform 10 jumping jacks at a time. After each set, it asks,"Are you tired?"
total_jumping_jacks = 0
for i in range(10):
    total_jumping_jacks += 10
    print("You completed 10 jumping jacks.")
    
    tired = input("Are you tired? ")

    if tired.lower() == "yes" or tired.lower() == "y":
        skip = input("Do you want to skip the remaining sets? ")

        if skip.lower() == "yes" or skip.lower() == "y":
            break

print("You completed a total of", total_jumping_jacks, "jumping jacks.")
