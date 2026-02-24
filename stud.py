students = [
        ("GLORY", 20),
        ("PAUL", 15),
        ("MARY", 10),
        ("GEORGE", 19),
        ("CHARLES", 12)
    ]

student_info = {
    "GLORY":{"age":18, "grade":8},
    "PAUL":{"age":14, "grade":8},
    "MARY":{"age":20, "grade":8},
    "GEORGE":{"age":15, "grade":8},
    "CHARLES":{"age":16, "grade":8}
    }

#Print all students and scores
print("All students:")
    
for student_name, score in students:
    print(f"{student_name} - {score}")

#Get student details
name = input("Enter the student's name to view details: ").upper()

if name in student_info:
    stud_info = student_info[name]
    score = dict(students)[name]
    print(f"Name: {name}\nScore: {score}\nAge: {stud_info['age']}\nGrade: {stud_info['grade']}")
else:
    print("Student not found")

#Calculate class stats   
scores = []
for score in students:
   scores.append(score[1])
average_score = sum(scores) / len(scores)
highest_score = max(scores)
minimum_score = min(scores)

print(f"Class Average Score: {average_score}")

for student_name, score in students:
    if score == highest_score:
        print(f"Highest Score: {highest_score} ({student_name})")
        
    if score == minimum_score:
        print(f"Lowest Score: {minimum_score} ({student_name})")
        


    

    
    
    
