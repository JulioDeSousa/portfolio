GBU = 10
GB1 = 20
GB2 = 30
GB3 = 40
GB4 = 50
GB5 = 60
GB6 = 70
GB7 = 80
GB8 = 90
GB9 = 100

# The following function is for data validation in the range of 1-100
def validate_mark_range(mrk):
    while mrk < 1 or mrk > 100:  # Changed 0 to 1 to match prompt "1-100"
        print("Not in range, please re-enter mark")
        mrk = int(input("Enter your mark from 1-100: "))
    return mrk

num_students = int(input("Enter number of students: "))

student_results = []  # List to hold results for all students

for x in range(1, num_students + 1):
    stuName = input(f"Enter student {x}'s name: ")
    mark = int(input(f"Enter {stuName}'s mark from 1-100: "))
    mark = validate_mark_range(mark)

    if mark < GBU:
        grade = "U"
    elif mark <= GB1:
        grade = "1"
    elif mark <= GB2:
        grade = "2"
    elif mark <= GB3:
        grade = "3"
    elif mark <= GB4:
        grade = "4"
    elif mark <= GB5:
        grade = "5"
    elif mark <= GB6:
        grade = "6"
    elif mark <= GB7:
        grade = "7"
    elif mark <= GB8:
        grade = "8"
    elif mark <= GB9:
        grade = "9"
    else:
        grade = "Invalid"  # Safety catch, but should not happen

    print(f"Grade for this student: {grade}")

    # Append a tuple or dict of student info to the results list
    student_results.append({"Name": stuName, "Mark": mark, "Grade": grade})

# Save results to a file
filename = "student_grades.csv"
with open(filename, "w") as file:
    file.write("Name,Mark,Grade\n")
    for student in student_results:
        file.write(f"{student['Name']},{student['Mark']},{student['Grade']}\n")

print(f"Results saved to {filename}")
