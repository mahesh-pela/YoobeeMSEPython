# data = open("junk.txt")   #default is open for reading
# for line in data:  # process file line by line
#     print(line[0:-1])  #print the line without its final \n char
# data.close()  #do not need the file any more


# data = open("junk.txt")   #default is open for reading
# lines = data.readlines()
# for line in lines:  # process file line by line
#     print(line[0:-1])  #print the line without its final \n char
# data.close()  #do not need the file any more



# # writeline examples
# lines = ["First line", "Second line", "Third line"]
# with open("without_newlines.txt", "w", encoding = "utf-8") as file:
#     file.writelines(lines)

# lines = ["First line\n", "Second line\n", "Third line\n"]
# with open("with_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)

#for loop example
# names = ["Ana", "Ben", "Chen"]
# names.append("Mia")
# for name in names:
#     print(f"Hi {name}")


# with open("demo_file.txt", encoding="utf-8-sig") as source:
#     lines = source.readlines()
# print("Line count: ",len(lines))
# print("First Line: ", lines[0].strip())


# set operations
group_A = {"Ana", "Ben"}
group_B = {"Ben", "Chen"}

print(group_A.union(group_B))