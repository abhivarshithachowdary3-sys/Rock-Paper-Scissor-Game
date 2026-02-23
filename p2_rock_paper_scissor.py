import random
choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors!")

round = int(input("Enter number of rounds you want to play:"))
win_score = round // 2 + 1

print(f"Best of {round} rounds. First to {win_score} wins!")
print("-" * 40)

while  player_score < win_score and computer_score < win_score:
    print("Round number:", player_score + computer_score + 1)
    player_choice = input("Enter your choice(rock/paper/scissors):").lower()

    if player_choice not in choices:
        print("Invalid Choice! Please enter rock, paper, or scissors")
        continue

    computer_choice = random.choice(choices)
    print(f"You Choose: {player_choice}")
    print(f"Computer Choice: {computer_choice}")

    if player_choice == "rock" and computer_choice == "paper":
        computer_score += 1
        print("Computer Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "rock" and computer_choice == "scissors":
        player_score += 1
        print("Player Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "rock" and computer_choice == "rock":
        print("It's a Tie! No points awarded")
        continue

    elif player_choice == "scissors" and computer_choice == "rock":
        computer_score += 1
        print("Computer Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "scissors" and computer_choice == "paper":
        player_score += 1
        print("Player Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "scissors" and computer_choice == "scissors":
        print("It's a Tie! No points awarded")
        continue

    elif player_choice == "paper" and computer_choice == "rock":
        player_score += 1
        print("Player Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "paper" and computer_choice == "scissors":
        computer_score += 1
        print("Computer Won the round!")
        print(f"Score:\n You: {player_score}\n Computer: {computer_score}")

    elif player_choice == "paper" and computer_choice == "paper":
        print("It's a Tie! No points awarded")
        continue


if player_score == win_score:
    print("Player won the game")

elif computer_score == win_score:
    print("Computer won the game")

else:
    print("It's a Tie")