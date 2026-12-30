from Student import avg, max_grade, status, min_grade
def read_grades():
    while True:
        raw_grades = input("Enter grades: ").replace(",", " ")
        try:
            grades = [float(item) for item in raw_grades.split()]
            if not grades:

                raise ValueError

            if any(grade < 0 or grade > 20 for grade in grades):




                print("Grades must be between 0 and 20.")
                continue


            return grades
        except ValueError:
            print("Invalid input. Enter one or more numbers.")
def main():
    student_name = input("Enter student name: ").strip()
    while not student_name:
        
        student_name = input("Student name cannot be empty. Enter student name: ").strip()
    grades = read_grades()


    average = avg(grades)

    print(f"Student: {student_name}")
    print(f"Avg = {average:g}")
    print(f"Max = {max_grade(grades):g}")
    print(f"Min = {min_grade(grades):g}")
    print(f"Status = {status(average)}")
if __name__ == "__main__":
    main()