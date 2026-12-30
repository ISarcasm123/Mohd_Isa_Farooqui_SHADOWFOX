# List
# You have a list of superheroes representing the Justice League. 
justice_league = ["Superman", "Batman","Wonder Woman","Flash","Aquaman","Green Lantern"]
# Perform the following tasks:

# 1. Calculate the number of members in the Justice League.
print("The number of members: ",len(justice_league))

# 2. Batman recruited Batgirl and Nightwing as new members. Add them to your list.
justice_league.append(["Batgirl", "Nightwing"])
print (justice_league, "\n")

# 3. Wonder Woman is now the leader of the Justice League. Move her to the beginning of the list.
for i in range(len(justice_league)):
    if justice_league[i] == "Wonder Woman":
        justice_league[i], justice_league[0] = justice_league[0], justice_league[i]
print (justice_league, "\n")

# 4. Aquaman and Flash are having conflicts, and you need to separate them. Choose either "Green Lantern" or "Superman" and move them in between Aquaman and Flash.
justice_league.remove("Green Lantern")
justice_league.insert(4, "Green Lantern")
print (justice_league, "\n")

# 5. The Justice League faced a crisis, and Superman decided to assemble a new team. Replace the existing list with the following new members: "Cyborg","Shazam","Hawkgirl","Martian Manhunter","Green Arrow".
justice_league = ["Superman"] + ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]

print (justice_league, "\n")

# 6. Sort the Justice League alphabetically. The hero at the 0th index will become the new leader.
justice_league.sort()
print(justice_league)
print("New Leader:", justice_league[0])

# (BONUS: Can you predict who the new leader will be?): Cyborg

