import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.match_skills import extract_skills

def rank_resumes(resume_names, resume_texts, job_desc):

    documents = resume_texts + [job_desc]

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    scores = similarity.flatten()

    final_scores = []
    matched_skills = []

    for i in range(len(scores)):
        skills = extract_skills(resume_texts[i])
        matched_skills.append(", ".join(skills))

        skill_score = len(skills) * 0.1
        total_score = scores[i] + skill_score

        final_scores.append(total_score)

    df = pd.DataFrame({
        "Resume": resume_names,
        "Score": final_scores,
        "Skills": matched_skills
    })

    df = df.sort_values(by="Score", ascending=False)

    df["Status"] = df["Score"].apply(
        lambda x: "Shortlisted" if x > 0.5 else "Rejected"
    )

    os.makedirs("outputs", exist_ok=True)
    df.to_csv("outputs/results.csv", index=False)

    return df