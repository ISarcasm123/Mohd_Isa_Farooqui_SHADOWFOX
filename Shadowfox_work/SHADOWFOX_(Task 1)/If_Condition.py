#If Condition:-

#Write a program to determine the BMI Category
height = float(input("Enter the height: "))
weight = float(input("Enter the weight: "))
BMI = weight/(height**2)

print("BMI:", BMI, end = " ")
if BMI>=30:
    print(" You are obese.")
elif 25<BMI<29:
    print(" You are overweight.")
elif 18.5<BMI<25:
    print(" You are normal.")
else:
    print(" You are underweight")


#Write a program to determine which country a city belongs to.
Australia = ["Sydney","Melbourne","Brisbane","Perth"]
UAE = ["Dubai","Abu Dhabi","Sharjah","Ajman"]
India = ["Mumbai","Bangalore","Chennai","Delhi"]

city_input = input("Enter the City: ")
if city_input in Australia:
    print(f"{city_input} is located in Australia")
elif city_input in UAE:
    print(f"{city_input} is located in UAE")
elif city_input in India:
    print(f"{city_input} is located in India")


#Write a program to check if two cities belong to the same country. Ask the user to enter two cities and print whether they belong to the same country or not.
city_input01 = input("Enter city_1: ")
city_input02 = input("Enter city_2: ")
if city_input01 and city_input02 in Australia :
    print(f"They are located in Australia")
elif city_input01 and city_input02 in UAE:
    print(f"They are located in UAE")
elif city_input01 and city_input02 in India:
    print(f"They are located in India")