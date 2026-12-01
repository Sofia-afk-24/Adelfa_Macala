scores = []

for i in range(1, 6):
    score = int(input(f"Enter Quiz {i} score: "))
    scores.append(score)

num_quizzes = len(scores)
total_score = sum(scores)
average_score = total_score / num_quizzes
highest_score = max(scores)
lowest_score = min(scores)

print("===== QUIZ SCORE REPORT =====")
print(f"Quiz Scores: {scores}")
print(f"Number of Quizzes: {num_quizzes}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")
print(f"Highest Score: {highest_score}")
print(f"Lowest Score: {lowest_score}")
print(f"Ascending: {sorted(scores)}")
print(f"Descending: {sorted(scores, reverse=True)}")
print(f"Original Scores: {scores}")
