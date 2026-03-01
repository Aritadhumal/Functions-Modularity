def calculate_average(subject1, subject2, subject3):
    average = (subject1 + subject2 + subject3) / 3
    return average   


def assign_grade(average_score):
    if 90 <= average_score <= 100:
        return 'A'
    elif 80 <= average_score <= 89:
        return 'B'
    elif 70 <= average_score <= 79:
        return 'C'
    elif 60 <= average_score <= 69:
        return 'D'
    else:
        return 'F'



#student 1
avg1 = calculate_average(85, 92, 78)
grade1 = assign_grade(avg1)
print("Student 1: Average =", avg1, ", Grade =", grade1)

# Student 2
avg2 = calculate_average(72, 68, 75)
grade2 = assign_grade(avg2)
print("Student 2: Average =", avg2, ", Grade =", grade2)

# Student 3
avg3 = calculate_average(95, 88, 91)
grade3 = assign_grade(avg3)
print("Student 3: Average =", avg3, ", Grade =", grade3)