# def fahrenheit(degrees_c):
#     degrees_f = (9.0 / 5.0) * degrees_c + 32.0
#     return degrees_f

# print(fahrenheit(40))

# def print_highest_mark(marks):
#     print(max(marks))

# def highest_mark(marks):
#     return max(marks)

# marks = [78, 92, 85]

# print_highest_mark(marks)
# top = highest_mark(marks)
# print(top + 5)


#string methods
message = "hello world"
print(message.capitalize())
print(message.find("world", 0, 5))
print(message.lower())
print(message.upper())
print(message.startswith("world", 6))
print(message.split())

message = "Hello {name} you are {age} years old"
print(message.format(name="Alice", age = 30))
