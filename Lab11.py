import os
import matplotlib.pyplot as plt

# student_name: [assignment grades]
grade_dict = {}
id_dict = {}

assignment_name_dict = {}
assignment_point_dict = {}

assignment_grade_dict = {}

student_file = open('data/students.txt', 'r')
lines = student_file.readlines()
student_file.close()

for line in lines:
    id = int(line.strip()[:3])
    name = line.strip()[3:]
    id_dict[name] = id

assignment_file = open('data/assignments.txt', 'r')
lines = assignment_file.readlines()
assignment_file.close()

i = 0

current_name = ''
current_id = 0
for line in lines:
    if i % 3 == 0:
        current_name = line.strip()
    elif i % 3 == 1:
        current_id = int(line.strip())
    else:
        pts = int(line.strip())
        assignment_name_dict[current_name] = current_id
        assignment_point_dict[current_id] = pts
    i += 1

print(assignment_name_dict)
print(assignment_point_dict)
print(id_dict)


submissions = os.listdir('data/submissions')
for submission in submissions:
    file = open(f'data/submissions/{submission}', 'r')
    line = file.readline().strip().split("|")

    student_id = int(line[0])
    assignment_id = int(line[1])
    percentage = int(line[2])

    points_earned = assignment_point_dict[assignment_id] * (percentage/100)

    if student_id in grade_dict:
        grade_dict[student_id].append(points_earned)
    else:
        grade_dict[student_id] = [points_earned]

    if assignment_id in assignment_grade_dict:
        assignment_grade_dict[assignment_id].append(percentage)
    else:
        assignment_grade_dict[assignment_id] = [percentage]

print(grade_dict)
print(assignment_grade_dict)


print(
'''1. Student grade
2. Assignment statistics
3. Assignment graph
'''
)

a = int(input('Enter your selection: '))

while True:
    if a == 1:
        student_name = input("What is the student's name: ")
        points = 0
        if student_name not in id_dict:
            print("Student not found")
            break

        for grade in grade_dict[id_dict[student_name]]:
            points += grade
        final = points / 10
        print(f"{final:.0f}%")
    elif a == 2:
        assignment_name = input("What is the assignment name: ")
        if assignment_name not in assignment_name_dict:
            print("Assignment not found")
            break

        grades = assignment_grade_dict[assignment_name_dict[assignment_name]]
        high_grade = 0
        low_grade = 100
        avg = 0
        for grade in grades:
            if grade > high_grade:
                high_grade = grade
            if grade < low_grade:
                low_grade = grade
            avg += grade
        avg /= len(grades)

        print(
            f'''Min: {low_grade:.0f}%
Avg: {avg:.0f}%
Max: {high_grade:.0f}%
    ''')
    elif a == 3:
        assignment_name = input("What is the assignment name: ")
        if assignment_name not in assignment_name_dict:
            print("Assignment not found")
            break
        grades = assignment_grade_dict[assignment_name_dict[assignment_name]]

        plt.hist(grades, bins = [0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100])
        plt.show()

    break



