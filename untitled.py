# New Python file
import random 

print("Hello and welcome to number guessing game!")
print("I will first select a number between 1-100.")
print("Your work is to guess the number in less than 5 tries.")
print("If you manage to guess within 5 tries you get a final reward.")
print("Alright then, ALL THE BEST!")

number = random.randint(1,100)
tries = 0 

while True:
  guess = int(input("Take a guess:"))
  tries += 1

  if guess > number:
    print("Too high! think a bit lower.")
  elif guess < number:
    print("Too low! think a bit higher.")
  else:
    print(f"less goo! you got it in {tries} tries.")
    if tries < 5:
      print(f"You guessed it in {tries} tries, so you will receive 10$ as reward.")
    else:
      print(f"Your tries were {tries}, Unfortunely thats more than 5 tries better luck next time.")
      break 


