import random

player  = str(input("Rock, Paper, or Scissors? ")).lower()
bot = random.randint(1,3)

if bot == 1:
    bot = "rock"
elif bot == 2:
    bot = "paper"
elif bot == 3:
    bot = "scissors"
print("Bot: ", bot)

if player == bot:
    print("It is a tie.")
elif (player == "rock" and bot == "scissors") or (player == "scissors" and bot == "paper") or (player == "paper" and bot == "rock"):
    print("You won!")
else:
    print("You lost!")

