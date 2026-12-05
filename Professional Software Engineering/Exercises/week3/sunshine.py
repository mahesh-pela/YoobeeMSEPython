# with open("christchurch_sunshine.csv", encoding = "utf-8") as file:
#     line = file.readline()

#     while line and line.strip():
#         line = file.readline()
#     file.readline() #skip the section heading
#     file.readline()

#     for line in file:
#         if not line.strip():
#             break
#         fields = line.strip().split(",")
#         date = fields[1]
#         print(int(date[4:6]), int(date[6:8]), float(fields[3]))

# #using a function
# def process_data_line(line):
#     fields = line.strip().split(",")
#     date = fields[1]
#     month = int(date[4:6])
#     day = int(date[6:8])
#     sunshine = float(fields[3])
#     print(month, day, sunshine)

# with open("christchurch_sunshine.csv", encoding = "utf-8") as file:
#     #read through the station
#     line = file.readline()
#     while line and line.strip():
#         line = file.readline()

#     file.readline()
#     file.readline()

#     for line in file:
#         if not line.strip():
#             break
#         process_data_line(line)


# writing the sunshine readings to the csv
# with open("sunshine_output.csv")
# with open("sunshine_output.csv", "w", encoding="utf-8") as output:
#     output.write("month, day, sunshine_hours\n")
#     for line in lines["first_row"]:
#         if(line.strip()== ""):
#             break
#         fields = line.strip().split(",")
#         date = fields[1]
#         month = int(date[4:6])
#         day = int(date[6:8])
#         sunshine = float(fields[3])
#         output.write(f"{month}, {day}, {sunshine:.3f}\n")