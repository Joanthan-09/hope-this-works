# This  comment 
# They are notes for programmers
# Comments are ignored by python
print("Hello World") 
# Variables store infor for later
name="Alice" # storing string variable
# string variables are normally enclosed in quotes
age=30       #storing an interger in a avriable
#int are whole numbers without deciamls
height= 5.5  #storing floats in a variable
#floats are numbers with decimals
is_student= True #stooring boolean variable
#boolean are true or false statements
#printing the variables

print("Name:", name)
print("age:", age)
print("height:", height)
print("is student:", is_student)

#Concatenating strings is what we do to join them
#Variables togetrher for display
#its represented by a + symbol

print("hello my name is " + name + ",I am  " + str(age) + " years old, my height is " + str(height) + " feet, and it its " + str(is_student))

#f-string are another way to format strings
print(f"Hello, my name is {name}, I am {age} years old, my height is {height} feet, and it is{is_student}")

city="New York"
temperture= 72.5
is_raining= False
num_friends= 5
favorate_food = "pizza"

print(f"I am going to {city} with {num_friends} freinds. The temperture is {temperture}, plus its not raining so we will eat our favorate food, {favorate_food}")