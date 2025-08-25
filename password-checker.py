from common_passwords import weak_password

# Part one: length, at least 12 characters
password = input("Enter password: ")
# if  len(password) < 12:
#     print("You've not entered enough characters")
# else:
#     print("Good length. Your password has",+  len(password), "" + "characters")

# Part two: Complexity, uppercase & lowercase, include numbers and special characters
# def is_there_a_capital_and_lower_letter(given_password):
special_characters = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")"]
capital_letters_present = False
lowercase_letters_present = False
are_numbers_included = False
are_special_characters_present = False
for i in password:
    if i.isupper():
        capital_letters_present = True

    if i.islower():
        lowercase_letters_present = True

    if i.isdigit():
        are_numbers_included = True

    if i in special_characters:
        are_special_characters_present = True

if len(password) < 12:
    print("You've not entered enough characters (at least 12 characters)")
if not capital_letters_present:
    print("MUST contain CAPITAL letters")
if not lowercase_letters_present:
    print("Lowercase letters missing")
if not are_numbers_included:
    print("Lacking numbers")
if not are_special_characters_present:
    print("bring in special characters")

# Part three: Unpredictability
if password in weak_password:
    print("That password is found in the weak password database")
