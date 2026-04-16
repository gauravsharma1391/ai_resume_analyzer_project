def load_skills():
    with open("dataset/skills.txt", "r") as f:
        return [s.strip().lower() for s in f.readlines()]


def match_skills(text):
    skills = load_skills()
    found = []

    text = text.lower()

    for skill in skills:
        if skill in text:
            found.append(skill)

    return list(set(found))