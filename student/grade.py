
def avg(grades):
    sum_grades = sum(grades)
    average = sum_grades / len(grades)
    return average


def max_grade(grades):
    highest_grade = grades[0]

    for grade in grades:
        if grade > highest_grade:
            highest_grade = grade

    return highest_grade


def min_grade(grades):
    lowest_grade = grades[0]

    for grade in grades:
        if grade < lowest_grade:
            lowest_grade = grade

    return lowest_grade
