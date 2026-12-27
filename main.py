
from Student.grades import avg, max_grade, min_grade
from Student.status import check_status


student_name = input("Enter student name: ").strip()

while not student_name:
    print("Name cannot be empty!")
    student_name = input("Enter student name: ").strip()


while True:
    try:
        number_of_grades = int(input("Enter number of grades: "))

        if number_of_grades > 0:
            break

        print("Number of grades must be positive.")

    except ValueError:
        print("Invalid input! Enter an integer.")


grades = []

for number in range(1, number_of_grades + 1):

    while True:
        try:
            score = float(input(f"Enter grade {number}: "))

            if 0 <= score <= 20:
                grades.append(score)
                break

            print("Grade must be between 0 and 20.")

        except ValueError:
            print("Invalid grade! Try again.")


student_average = avg(grades)
maximum = max_grade(grades)
minimum = min_grade(grades)

student_status = check_status(student_average)


print("\n========== Student Report ==========")
print("Name:", student_name)
print("Average:", round(student_average, 2))
print("Highest Grade:", maximum)
print("Lowest Grade:", minimum)
print("Status:", student_status)
print("====================================")
