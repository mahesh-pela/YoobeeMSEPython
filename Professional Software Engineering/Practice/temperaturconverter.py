
#taking user input
temperature = input("Enter the temperature either in Fahrenhiet or Celsius starting with prefix F or C: ")

#function for converting temperature to fahrenheit
def celsius_to_fahrenheit(temp):
    return f"{temp * 9 / 5 + 32:.2f}°F"

#function to convert temp to celsius
def fahrenheit_to_celcius(temp):
    return f"{(temp - 32) * 5 / 9:.2f}°C"

def display(user_input):
    user_input = user_input.upper()
    print(user_input)
    unit = user_input[:1]
    temp = user_input[1:]

    #converting into float
    converted_temp = float(temp)

    # print(unit)
    # print(type(converted_temp))

    #keeping validation
    if unit not in ("C","F"):
        return "Invalid Format please use prefix F or C with the temperature"

    if(unit == "C"):
        return celsius_to_fahrenheit(converted_temp)
    
    elif(unit == "F"):
        return fahrenheit_to_celcius(converted_temp)

print(display(temperature))
    

