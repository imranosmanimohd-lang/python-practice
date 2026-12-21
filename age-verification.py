# Frontend 
print("Welcome to Age verifier")
age = int(input("Enter your age in digits: "))
#backend age verification 
if age >= 18:
  print("Adult")
elif age < 18:
  print("Minor")
else:
  print("Invalid age entered")
