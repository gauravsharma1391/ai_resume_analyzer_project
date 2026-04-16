def score_resume(skills):
    total_possible = 20
    score = (len(skills) / total_possible) * 100
    return round(score, 2)