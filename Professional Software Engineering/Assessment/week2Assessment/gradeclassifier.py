user_input = input("Enter the student scores [score1, score2, score3,...]: ")
print(f"User input: {user_input}")

#removing brackets
scores = user_input[1:-1].split(",")

results = []

for score in scores:
    score = float(score)


    if score >= 90:
        grade = "A"

    elif score >= 80 and score < 90:
        grade = "B"

    elif score >= 70 and score < 80:
        grade = "C"

    elif score >= 60 and score < 70:
        grade = "D"

    else:
        grade = "F"

    results.append([score, grade])
 
for result in results:
    print(f"Score: {result[0]:.2f}, Grade: {result[1]}")