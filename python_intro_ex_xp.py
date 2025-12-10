# ##############Exercise 1 : Boolean Logic


# Declare a variable called first and assign it to the value "Hello World".
first = "Hello World"

# Write a comment that says "This is a comment."
# This is a comment

# Log a message to the terminal that says "I AM A COMPUTER!"
print("I AM A COMPUTER")

# Write an if statement that checks if 1 is less than 2 and if 4 is greater
# than 2. If it is, show the message "Math is fun."
if 1 < 2 and 4 > 2:
    print("Math is fun.")

# Assign a variable called nope to an absence of value.
nope = None

# Use the language’s “and” boolean operator to combine the language’s “true”
# value with its “false” value.

# Calculate the length of the string "What's my length?"
length_str = len("What's my length?")
print(length_str)

# Convert the string "i am shouting" to uppercase.
shouting_upper = "i am shouting".upper()
print(shouting_upper)

# Convert the string "1000"to the number 1000.
thousand_num = int("1000")
print(thousand_num)

# Combine the number 4 with the string "real" to produce "4real".
num = 4
print(f"{num}real")

# Record the output of the expression 3 * "cool".
triple_cool = 3 * "cool"
print(triple_cool)

# Record the output of the expression 1 / 0.
# print(1/0)

# Determine the type of [].
type_lst = type([])

# Ask the user for their name, and store it in a variable called name.
name = input("What is your name: ")

# Ask the user for a number. If the number is negative, show a message that
# says "That number is less than 0!" If the number is positive, show a
# message that says "That number is greater than 0!" Otherwise, show a
# message that says "You picked 0!.
number = int(input("choose a number: "))
if number < 0:
    print("That number is less than 0!")
elif number > 0:
    print("That number is greater than 0!")
else:
    print("You picked 0!")

# Find the index of "l" in "apple".
letter_l = "l"
word = "apple"
index = word.index(letter_l)
print(index)

# Check whether "y" is in "xylophone".
contains_y = "y" in "xylophone"

# Check whether a string called my_string is all in lowercase
my_string = input("Enter a string and check whether it is all in lowercase")
is_all_lowercase = my_string.islower()
print(is_all_lowercase)

# ############# Exercise 2 : cat's and dog's years

human_years = int(input("Human Year"))
cat_years = 0
dog_years = 0
if human_years == 1:
    cat_years = 15
    dog_years = 15
elif human_years ==2:
    cat_years = 24
    dog_years = 24
elif human_years>2:
    cat_years = 24+(human_years-2)*4
    dog_years = 24 + (human_years - 2) * 5
print([human_years, cat_years, dog_years])
