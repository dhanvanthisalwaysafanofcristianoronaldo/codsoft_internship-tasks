import random

print("👋 Welcome to Rock, Paper, Scissors!")
print("Let's see who wins – you or the computer.")

# Possible choices
choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
round_number = 1

def decide_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") \
         or (user == "scissors" and computer == "paper") \
         or (user == "paper" and computer == "rock"):
        return "win"
    else:
        return "lose"

while True:
    print(f"\n🔔 Round {round_number} ──────────────")
    print("Type your choice: rock, paper, or scissors")
    user_choice = input("👉 Your move: ").lower()

    if user_choice not in choices:
        print("⚠️ Oops! That's not a valid choice. Try again.")
        continue

    computer_choice = random.choice(choices)
    print(f"🤖 Computer chose: {computer_choice}")

    result = decide_winner(user_choice, computer_choice)

    if result == "win":
        print("🎉 You win this round!")
        user_score += 1
    elif result == "lose":
        print("🙁 You lose this round!")
        computer_score += 1
    else:
        print("😐 It's a tie this round!")

    print(f"\n📊 Score: You {user_score} ─ Computer {computer_score}")

    play_again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\n🏁 Final Scoreboard:")
        print(f"You: {user_score} | Computer: {computer_score}")
        if user_score > computer_score:
            print("🎉 Congratulations – you are the overall winner!")
        elif user_score < computer_score:
            print("🤖 Computer wins overall. Better luck next time!")
        else:
            print("😐 It's an overall tie!")
        print("\n👋 Thanks for playing! See you next time!")
        break
    round_number += 1
