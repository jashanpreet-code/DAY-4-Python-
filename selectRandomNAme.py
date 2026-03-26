import random

list1 = [""]
co = input("How many names do you want to enter? ")
for i in range(int(co)):
    name = input("Enter a name: ")
    list1.append(name)
    
random_name = random.choice(list1)
print(f"The selected random name is: {random_name}")