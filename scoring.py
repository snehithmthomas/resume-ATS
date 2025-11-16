import json
from sentence_transformers import SentenceTransformer, util
from fuzzywuzzy import fuzz

# load small light-weight embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# load skills
with open("skills.json", "r") as f:
    SKILLS = json.load(f)


def extract_skills(resume_text):
    resume_lower = resume_text.lower()
    found = []

    for skill in SKILLS:
        if fuzz.partial_ratio(skill.lower(), resume_lower) > 80:
            found.append(skill)

    return list(set(found))


def similarity_score(text1, text2):
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)
    return float(util.cos_sim(emb1, emb2))


def compute_ats_score(resume_text, jd_text):
    skills_found = extract_skills(resume_text)

    skill_match = len(skills_found) / len(SKILLS)

    semantic_match = similarity_score(resume_text, jd_text)

    # simple weighted scoring
    final_score = (
        (skill_match * 40) +             # 40%
        (semantic_match * 60)            # 60%
    )

    return round(final_score, 2), skills_found
