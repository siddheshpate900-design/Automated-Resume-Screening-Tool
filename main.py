import os
from src.extract_text import extract_text
from src.rank_resumes import rank_resumes

def load_resumes(folder):
    texts = []
    names = []

    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        text = extract_text(path)

        if text.strip() != "":
            texts.append(text)
            names.append(file)

    return names, texts

def main():

    print("\n=== RESUME SCREENING TOOL ===\n")

    resume_folder = input("Enter resume folder path: ").strip()

    if not os.path.exists(resume_folder):
        print("❌ Folder not found!")
        return

    print("\nEnter Job Description (Press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    job_desc = " ".join(lines).lower()

    resume_names, resume_texts = load_resumes(resume_folder)

    df = rank_resumes(resume_names, resume_texts, job_desc)

    print("\n=== FINAL RESULT ===\n")
    print(df)


if __name__ == "__main__":
    main()