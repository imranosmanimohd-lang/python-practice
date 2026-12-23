user_loop = "yes"
while True:
  print("Welcome to Mathcalc.io.")
  print("You can perform several Mathematical operations using Mathcal.io.")
  print("You can chose you numbers and the operator you would like to use to perform operation.")
  num1 = float(input("Enter the first number: "))
  num2 = float(input("Enter the second number: "))
  oper = input("Enter the operator (+,-,/,//,*,%,**): ")
  if oper == "+":
    sum = num1 + num2
    print(f"Result for your requested calculation is {sum}")
  elif oper == "*":
    product = num1 * num2
    print(f"Result for your requested calculation is {product}")
  elif oper == "-":
    diff = num1 - num2
    print(f"Result for your requested calculation is {diff}")
  elif oper == "/":
    if num2 == 0:
      print("Not defined")
    else:
      div = num1/num2
      print(f"Result for your requested calculation is {div}")
  elif oper == "//":
    floor = num1//num2
    print(f"Result for your requested calculation is {floor}")
  elif oper == "%":
    modul = num1%num2
    print(f"Result for your requested calculation is {modul}")
  elif oper == "**":
    power = num1 ** num2 
    print(f"Result for requested calculation is {power}")
  else:
    print("invalid operator or numbers")
  user_loop = input("Would you like to continue with more calculation (yes/no): ")
  if user_loop.lower() == "yes":
      continue 
  else:
      break 
