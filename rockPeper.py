import random

i = 0 

list1 = ["rock", "paper", "scissors"]

while i < 5:
    computer_choice = random.choice(list1)
    user_choice = input("Enter your choice (1 for rock, 2 for paper, 3 for scissors):")

    if computer_choice == list1[int(user_choice) - 1]:
        print(f"Both chose {computer_choice}. It's a tie!")
        i += 1
        
    elif computer_choice == "rock" and list1[int(user_choice) - 1] == "paper":
        print(f"you are winner {list1[int(user_choice) - 1]} beats {computer_choice}")
        
    elif computer_choice == "paper" and list1[int(user_choice) - 1] == "rock":
        print(f"you are winner {computer_choice} beats {list1[int(user_choice) - 1]}")
        
    elif computer_choice == "rock"and user_choice == "scissors":
        print(f"you are lost {computer_choice}  can't beats {list1[int(user_choice) - 1]}")
    
    elif computer_choice == "scissors" and list1[int(user_choice) - 1] == "rock":
        print(f"you are winner {list1[int(user_choice) - 1]} beats {computer_choice}")
    
    elif computer_choice == "paper" and list1[int(user_choice) - 1] == "scissors":
        print(f"you are winner {list1[int(user_choice) - 1]} beats {computer_choice}")
        
    elif computer_choice == "scissors" and list1[int(user_choice) - 1] == "paper":
        print(f"you are lost {computer_choice} can't beats {list1[int(user_choice) - 1]}")
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
    