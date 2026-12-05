infile = open("mean_temperature.txt", "r")

mean_temps = []
for line in infile:
    data = line.split()
    print(f"splitted data: {data}")
    mean_temp = float(data[3])
    print(f"mean data: {mean_temp}")
    mean_temps.append(mean_temp)
print(max(mean_temps))
infile.close()