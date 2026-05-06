SKILLS = [
    "python", "sql", "excel", "machine learning",
    "pandas", "numpy", "power bi", "tableau"
]

def extract_skills(text):
    found = []
    for skill in SKILLS:
        if skill in text:
            found.append(skill)
    return found