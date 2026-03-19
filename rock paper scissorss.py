import random
choices=["rock","paper","scissors"]
while True:
    player_choice=input("Enter rock, paper, or scissors (or 'quit' to exit): ").lower()
    if player_choice=="quit":
        print("Thanks for playing!")
        break
    if player_choice not in choices:
        print("Invalid choice. Please try again.")
        continue
    aichoice=random.choice(choices)
    print(f"AI chose: {aichoice}")
    if player_choice==aichoice:
        print("It's a tie!")
    elif (player_choice=="rock" and aichoice=="scissors") or (player_choice=="paper" and aichoice=="rock") or (player_choice=="scissors" and aichoice=="paper"):
        print("You win!")
    else:
        print("AI wins!")
