with open("demo_file.txt", encoding="utf-8") as output:
    lines = output.readlines()

#printing first 5 line
for line in lines[:5]:
    strippedline = line.rstrip()
    print(strippedline)

# counting lines
fairy_count = 0
for line in lines:
    if "fairy" in line.lower():
        fairy_count +=1

summary = f"Line containing 'fairy': {fairy_count}"

with open("summary_txt", "w", encoding="utf-8") as output:
    output.write(summary)