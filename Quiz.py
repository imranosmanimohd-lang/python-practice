#Create the list of questions on which the quiz is to be made 
Questions = [{"Question" : "What is the sum of 130+125+191 ?","Options" : ["A. 335","B. 456","C. 446","D. 426"], "Answer" : "C"}, {"Question" : "If we minus 712 from 1500, how much do we get ?","Options" : ["A. 788","B. 486","C. 449","D. 416"], "Answer" : "A"}, {"Question" : "50 times of 8 is equal to:","Options" : ["A. 1335","B. 400","C. 446","D. 426"], "Answer" : "B"},{"Question" : "110 divided by 10 is:","Options" : ["A. 11","B. 4","C. 6","D. 2"], "Answer" : "A"}]

#Intro and intial score setting  
Score = 0
Total = len(Questions)
print("-----Welcome to Math Quizz by MD-----")
print("You are expected to answer all the questions")
print("At each question you will recieve Options from A to D")
print("Select anyone of the following options, and the result will be displayed after that")
print("At the end of the quiz you will recieve your final score")
print("----ALL THE BEST----")

#Quizz making 
for i, n in enumerate(Questions, 1):
  print(f"\nQ.{i}. {n["Question"]}")
  for option in n["Options"]:
    print(option)
  user_answer = input("Enter Your answer here: ").upper().strip()
  #Answer checking 
  if user_answer == n["Answer"]:
    print("Correct answer! You have added a point to your net score")
    Score += 1
  else:
    print("Wrong! no point added")
    print(f"Correct answer is {n["Answer"]}")
print("-----Quizz is completed-----")
print(f"Your final score is {Score}")
print("Thank You =)")
