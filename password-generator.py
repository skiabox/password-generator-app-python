import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

total_of_characters = nr_letters + nr_symbols + nr_numbers

password_list = []

for number in range(nr_letters):
    # choose randomly between 3 lists
    random_letter_char = random.choice(letters)
    password_list.append(random_letter_char)

for number in range(nr_symbols):
    random_symbol_char = random.choice(symbols)
    password_list.append(random_symbol_char)

for number in range(nr_numbers):
    random_number_char = random.choice(numbers)
    password_list.append(random_number_char)


print("Generated password list before shuffle is:", password_list)
random.shuffle(password_list)
print("Generated password list after shuffle is:", password_list)

password = ""

for char in password_list:
    password += char

print(f"Your password is: {password}")