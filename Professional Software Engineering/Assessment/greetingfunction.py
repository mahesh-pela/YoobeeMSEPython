fullname = input("Enter your first and last name separated by a single space: ")

def greet(name):
    space = name.find(" ")

    first_name = name[:space]
    last_name = name[space + 1:]

    first_name = first_name.capitalize()
    last_name = last_name.capitalize()

    print(f"Hi {first_name} {last_name}")

greet(fullname)