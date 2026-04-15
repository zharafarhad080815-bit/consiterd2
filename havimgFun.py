text=str(input("enter a string: "))
print("the string is: ",text)
print("the length of the string is: ",len(text))
print("the string in uppercase is: ",text.upper())
print("the string in lowercase is: ",text.lower())
reversed_text=text[::-1]
print("the reversed string is: ",reversed_text)
text+=" World"
print("the updated string is: ",text)
print("the string starts with 'Hello': ",text.startswith("Hello"))
print("the string ends with 'World': ",text.endswith("World"))
print("the string contains 'lo Wo': ", "lo Wo" in text)
# --- IGNORE ---
print("the string after replacing 'Hello' with 'Hi': ",text.replace("Hello","Hi"))
print("the string after removing spaces: ",text.replace(" ",""))
#operation
A=10
B=5
C=A+B
print("The sum of A and B is: ",C)
D=A-B
print("The difference of A and B is: ",D)
E=A*B
print("The product of A and B is: ",E)
F=A/B
print("The quotient of A and B is: ",F)
g=A%B
print("The remainder of A divided by B is: ",g)
if A > B:
    print("A is greater than B")
elif A < B:
    print("A is smaller than B")
else:
    print("A is equal to B")
sunrise_time = "6:00 AM"
sunset_time = "6:00 PM"
print("The sunrise time is: ", sunrise_time)
print("The sunset time is: ", sunset_time)
sunny=input("Is it sunny today? (yes/no): ")
temperature=int(input("Enter the temperature in degrees Celsius: "))
if sunny.lower() == "yes" and temperature > 25:
    print("It's a great day to go outside and enjoy the sunshine.")
elif sunny.lower() == "no" and temperature < 20:
    print("It's a good day to stay indoors and read a book.")
else:
    print("It's a moderate day. You can do either activity.")
ch=input("Enter a character: ")
if ((ch >= 'a' and ch <= 'z') or (ch >= 'A' and ch <= 'Z')):
    print("The character is a letter.")
else:
    print("The character is not a letter.")
    if ch.isdigit():
        print("The character is a digit.")
    else:
        print("The character is a special character.")
character=input("Enter a character: ")
anime=input("Enter your favorite anime: ")
print(f"The character {character} is from the anime {anime}.")

a=int (input("enter a number for a: "))
b=int (input("enter a number for b: "))
c=int (input("enter a number for c: "))
if a > b and a > c:
    print("a is the greatest number")
elif b > a and b > c:
    print("b is the greatest number")
else:
    print("c is the greatest number")

x=int (input("Enter a number for x: "))
y=int (input("Enter a number for y: "))
z=int (input("Enter a number for z: "))
B=int (input("Enter a number for B: "))
result = x + y * z / B
print("The result is:", result)
name=input("Enter your name: ")
age=int (input("Enter your age: "))
print("Hello,", name, "you are", age, "years old.")

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=int(input("Enter the third number: "))
d=int(input("Enter the distance in kilometers: "))
total_time = a + b + c
average_speed = d / total_time
print("The average speed is:", average_speed, "km/h")
if average_speed > 60:
    print("The average speed is above the speed limit.")
else:
    print("The average speed is within the speed limit.")
#Write a program to select a ride according to your preference. The ride is divided into two major categories: 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. To give the user better selection options.
print("Welcome to Ride is Fun!")
print("Please select a category:")
print("1. Bike")
print("2. Car")
category = int(input("Enter your choice (1 or 2): "))
if category == 1:
    print("You selected Bike. Please select a type:")
    print("1. Mountain Bike")
    print("2. Road Bike")
    bike_type = int(input("Enter your choice (1 or 2): "))
    if bike_type == 1:
        print("You selected Mountain Bike.")
    elif bike_type == 2:
        print("You selected Road Bike.")
    else:
        print("Invalid choice for bike type.")
elif category == 2:
    print("You selected Car. Please select a type:")
    print("1. Sedan")
    print("2. SUV")
    car_type = int(input("Enter your choice (1 or 2): "))
    if car_type == 1:
        print("You selected Sedan.")
    elif car_type == 2:
        print("You selected SUV.")
    else:
        print("Invalid choice for car type.")
else:
    print("Invalid choice for category.")
#Write a program to check whether the student can take an exam or not. Students will be allowed only in two conditions: If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.
marrdic = input("Do you have a medical cause? (Y/N): ")
if marrdic == 'Y': 
    print("You are allowed to take the exam.")
else:
    attendance = float(input("What is your attendance percentage? "))
    if attendance > 75:
        print("You are allowed to take the exam.")
    else:
        print("You are not allowed to take the exam.")
#Write a program to calculate the electricity bill. The bill is calculated by checking the number of units consumed. Suppose the user is consuming less than 50 units. The per-unit cost will be 2.60, and the tax on that bill will be 25. If a user is consuming more than 50 but less than 100. Then the per-unit cost will be 3.25, and the tax on that bill will be 35 If the user is coming more than 100 and less than 200. Then the per-unit cost will be 5.26, and the tax will be 45 And above 200, the cost of the unit is 8.45, and the tax is 75.
units = float(input("Enter the number of units consumed: ")) 
if units < 50:
    cost_per_unit = 2.60
    tax = 25
elif 50 <= units < 100:
    cost_per_unit = 3.25
    tax = 35
elif 100 <= units < 200:
    cost_per_unit = 5.26
    tax = 45
else:
    cost_per_unit = 8.45
    tax = 75
bill_amount = (units * cost_per_unit) + tax
print(f"Your electricity bill is: {bill_amount:.2f}")
#Write a program to check the age entered by the user is between 10 to 20 years or not?
age = int(input("Enter your age: "))
if 10 <= age <= 20:
    print("Your age is between 10 and 20.")
else:
    print("Your age is not between 10 and 20.")