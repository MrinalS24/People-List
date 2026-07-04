people = ["Palak", "Nisha", "Neha", "Priya", "Monty", "Kevin", "Aman"]

people.append("Karan")
print(people)

people.insert(2, "Riya")
print(people)

people.remove("Aman")
print(people)

length = len(people)
print(length)

people.index("Neha", 0, length)
print(people)

people.sort()
print(people)

people.sort(reverse = True)
print(people)

for i in people:
    if i == "Priya":
        print("Yes")
    else:
        pass

print(people)
