# Empty list of marks and subjects
subjects = []
marks = []
#Ask number of subjects 
n = int(input("Enter the number of subjects you have: "))

#iterate through ussing for loop and ask marks for each subject 
for i in range(n):
  sub = input(f"Enter the {i+1} subject: ")
  mark = float(input(f"Enter the mark secured in {sub} out of 100:"))
  subjects.append(sub)
  marks.append(mark)

#total and percentage calculation
total = sum(marks)
percentage = total / n 

#grade calculation 
if percentage >=90:
  grade = "A"
elif percentage >= 80 and percentage < 90:
  grade = "B"
elif percentage >= 70 and percentage < 80:
  grade = "C"
elif percentage < 70 and percentage >=60:
  grade = "D"
else:
  grade = "E"

#final result display 
print("----Final Result----")
for i in range(n):
  print(f"{subjects[i]} : {marks[i]}")
print(f"Total marks: {total}")
print(f"Percentage: {percentage}")
print(f"Grade: {grade}")