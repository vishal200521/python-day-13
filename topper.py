# this file is about topper in the class

# 1. Read total number of students
total_students = int(input("Enter total number of students: "))

telugu_marks = []
english_marks = []
hindi_marks = []
maths_marks = []
science_marks = []
social_marks = []
total_marks = []      # storing each student total marks
students_name = []    # stores students names

# Read student details
for i in range(total_students):
    name = input("Enter student name: ")
    students_name.append(name)

    telugu = int(input("Enter Telugu marks: "))
    english = int(input("Enter English marks: "))
    hindi = int(input("Enter Hindi marks: "))
    maths = int(input("Enter Maths marks: "))
    science = int(input("Enter Science marks: "))
    social = int(input("Enter Social marks: "))

    telugu_marks.append(telugu)
    english_marks.append(english)
    hindi_marks.append(hindi)
    maths_marks.append(maths)
    science_marks.append(science)
    social_marks.append(social)

    total = telugu + english + hindi + maths + science + social
    total_marks.append(total)

# Find maximum marks
max_marks = max(total_marks)

# Find topper indexes
topper_inds = []
for i in range(total_students):
    if total_marks[i] == max_marks:
        topper_inds.append(i)

# Print topper details
print("\nTopper Details:")
for i in topper_inds:
    print("Name:", students_name[i])
    print("Total Marks:", total_marks[i])