# numbers = [1,2,3]
# squares = []

# for n in numbers:
#     squares.append(n ** 2)
#     print(f"after n = {n}, squares = {squares}")

# print(squares)


# numbers = [1,2,3,4,5,6]
# for n in numbers:
#     if n % 2 != 0:
#         print(f"numbers {n} and their squares {n ** 2}")

# scores = {"Mia": 48, "Leo": 71}
# updates = {"Mia": 56, "Ana": 45}

# merged_score = {**scores, **updates}
# filter = {name: score for name, score in merged_score.items() if score >= 50}
# print(filter)


# random number between 1 and 5
# import random

# for _ in range(5):
#     print(random.randint(1,5))

#practice
# name, _ = ("Mia", 21)
# for _ in range(3):
#     print(name)

# print(1_000 + 25)


# names = ["Mia", "Leo"]

# for number, name in enumerate(names, start=1):
#     print(f"{number}. {name}")

# names = ["Mia", "Leo"]
# scores = [72, 60]

# print(list(zip(names, scores)))
# #[('Mia', 72), ('Leo', 56)]

# for name, score in zip(names, scores):
#     print(name, score)

names = ["Mia", "Leo"]
scores = [72]

#strict true chceks and throws error as there is argument mismatch..
print(list(zip(names, scores, strict = True)))
