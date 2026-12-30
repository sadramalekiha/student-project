def avg(grades):
    if not grades:


        raise ValueError("Grades cannot be empty.")
    return sum(grades) / len(grades)






def max_grade(grades):
    if not grades:

        raise ValueError("Grades cannot be empty.")
    return max(grades)




def min_grade(grades):
    if not grades:
        raise ValueError("Grades cannot be empty.")

        
    return min(grades)