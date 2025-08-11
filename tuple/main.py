all = []

for i in range(3): 
    print("Enter information for Group {}:".format(i + 1))
    ga = input("What is the group name? ")
    gb = input("How many people are in the group? ")
    gc = input("When did they do it? ")
    gd = input("Where did they do it? ")
    ge = input("What medal did they get? ")
    
    group = (ga, gb, gc, gd, ge)
    all.append(group)

print("Which group's information do you want to see?")
print("1. Group 1")
print("2. Group 2")
print("3. Group 3")

choice = input("Enter 1, 2, or 3: ")

if choice in ['1', '2', '3']:
    index = int(choice) - 1
    group = all[index]
    print("Information for Group {}:".format(choice))
    print("Group name: {}".format(group[0]))
    print("Number of people: {}".format(group[1]))
    print("When: {}".format(group[2]))
    print("Where: {}".format(group[3]))
    print("Medal: {}".format(group[4]))
else:
    print("Invalid choice. Please enter 1, 2, or 3.")


