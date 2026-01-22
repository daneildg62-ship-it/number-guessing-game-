# A simple number guessing game in Python
print("Welcome to the Number Guessing game! Start Enjoying")
import random
secret_num= random.randint(1,100)
tries=0
while True:
 try:
      Guess = int(input("Enter your Guess between 1 to 100:"))
      tries += 1
      if Guess < secret_num:
         print("Too low, try again!")
      elif Guess > secret_num:
         print("Too high, try again!") 
      elif Guess == secret_num:
        print(f"Congratulations! You guessed it right! in {tries} tries. Good Bye!")
        break
 except ValueError:
    print("Invalid input! Please enter a valid number between 1 to 100.")
