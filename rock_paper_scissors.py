import random
def get_player_choice():
    while True:
        choice = input("Enter rock, paper, or scissors:") .lower()
        if choice in ["rock", "paper", "scissors"]:
            return choice 
        else:
            print("Invalid choice. Please try again")
    
def get_computer_choice():
    choice = random.choice(["rock", "paper", "scissors"])
    print(f"Computer chose: {choice}")
    return choice

def get_winner(player, computer):
    if player == computer:
        return "draw"
    elif player =="rock" and computer =="scissors":
        return "player"
    elif player =="scissors" and computer =="paper":
        return "player"
    elif player =="paper" and computer =="rock":
        return "player"
    else:
        return "computer"
    
def play_game():
    player_score  = 0
    computer_score = 0
    while player_score < 3 and computer_score < 3:
        player = get_player_choice()
        computer = get_computer_choice()
        winner = get_winner(player, computer)
        if winner =="player":
            player_score += 1 
            print(f"You win this round! Score - You: {player_score} Computer: {computer_score}")
        elif winner =="computer":
            computer_score += 1
            print(f"Computer wins this round! Score - You: {player_score} Computer: {computer_score}")
        else:
            print(f"It is a draw! Score - You: {player_score} Computer: {computer_score}")

            if player_score == 3:
                print("You won this match!!!")
            else:
                print("Computer won the match! You lose (")

play_game()