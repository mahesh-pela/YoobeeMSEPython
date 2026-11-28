# name = "Isabel"
# height = 2.445666
# s = "Name: {1:.2f}, height: {0}".format(name, height)
# print(s)


#list methods
# strings = ["Hello", "World", "Python"]
# print(' '.join(strings))
# print(','.join(strings))
# print("\n".join(strings))
# print('-'.join(strings))
# print("".join(strings))

# L = [1,2,2,3]
# L2 = [4,5]

# L.append(4)
# last_item = L.pop()
# index = L.index(2)
# count = L.count(2)
# L.extend(L2)
# combined_list = L + L2

# L.insert(1,2)
# L.remove(2)
# L.pop(2)


bird_counts = {'kea': 42, 'weka': 14, 'kiwi': 56}
print(bird_counts.get('kea'))
print(bird_counts.get('kereru',99))
print(bird_counts.keys()) # returns the key of the dictionary
print(bird_counts.items())  # returns the key and value pair