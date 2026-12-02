#taking user input
weight = float(input("Enter the weight in kg: "))
height = float(input("Enter the height in metres(m): "))

bmi_score = weight / (height ** height)

if bmi_score < 18.5:
    print(f"Your bmi score is: {bmi_score:.2f}")
    print("You are underweight")

elif bmi_score >= 18.5 and bmi_score < 24.9:
    print(f"Your bmi score is: {bmi_score:.2f}")
    print("Your weight is normal")

elif bmi_score >= 25 and bmi_score < 29.9:
    print(f"Your bmi score is: {bmi_score:.2f}")
    print("You are overweight")

else:
    print(f"Your bmi score is: {bmi_score:.2f}")
    print("You are obese")