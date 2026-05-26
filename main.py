password = input("enter the password")
has_upper = False
has_number = False
has_special = False
special_characters = "!@#$%^&*"
for char in password:
    if char.isupper():
        has_upper = True
    if char.isdigit():
        has_number = True
    if char in special_characters:
        has_special = True
if len(password) < 6:
    print("Weak Password")

elif has_upper and has_number and has_special and len(password) >= 8:
    print("Strong Password")

else:
    print("Medium Password")    