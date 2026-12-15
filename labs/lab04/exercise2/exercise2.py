# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    if len(scores) < 3:
        return 0
    scores.remove(max(scores))
    scores.remove(min(scores))
    final_score = sum(scores) / len(scores)
    return final_score