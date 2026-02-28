import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "Python", "Java", "C++", "SQL",
    "Machine Learning", "Deep Learning",
    "Data Analysis", "React", "Django"
]

def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None

def extract_skills(text):
    skills_found = []
    for skill in SKILLS_DB:
        if skill.lower() in text.lower():
            skills_found.append(skill)
    return skills_found

def extract_education(text):
    education_keywords = ["Bachelor", "Master", "B.Tech", "M.Tech", "PhD"]
    education = []
    for keyword in education_keywords:
        if keyword.lower() in text.lower():
            education.append(keyword)
    return education

def extract_experience(text):
    experience_keywords = ["Experience", "Intern", "Developer", "Engineer"]
    experience = []
    for keyword in experience_keywords:
        if keyword.lower() in text.lower():
            experience.append(keyword)
    return experience

def parse_resume(text):
    data = {
        "Name": extract_name(text),
        "Skills": extract_skills(text),
        "Education": extract_education(text),
        "Experience": extract_experience(text)
    }
    return data