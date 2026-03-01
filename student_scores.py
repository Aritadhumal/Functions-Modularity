def find_top_performer(student_scores):
    highest_score = 0      
    top_student = ""       
    
    for name, score in student_scores.items():
        if score > highest_score:
            highest_score = score
            top_student = name
    
    return top_student
scores = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Karan": 88
}
top_name = find_top_performer(scores)
print("Top Performer:", top_name, "with score", scores[top_name])
