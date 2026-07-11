import re
import string
import nltk
import spacy

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

print("=" * 60)
print("RESUME SKILL EXTRACTOR")
print("=" * 60)

# Read resume
with open("resume.txt", "r", encoding="utf-8") as file:
    resume = file.read()

print("\nResume Loaded Successfully!")

# Remove URLs
resume = re.sub(r"http\S+", " ", resume)

# Remove Emails
resume = re.sub(r"\S+@\S+", " ", resume)

# Remove Phone Numbers
resume = re.sub(r"\+?\d[\d\s\-]{8,}\d", " ", resume)

# Tokenization
tokens = word_tokenize(resume)

print("\nTotal Tokens :", len(tokens))

# Remove Stop Words
stop_words = set(stopwords.words("english"))

clean_tokens = []

for token in tokens:

    if token.lower() not in stop_words:

        if token not in string.punctuation:

            clean_tokens.append(token)

print("Clean Tokens :", len(clean_tokens))

# spaCy Processing
doc = nlp(resume)

# ==========================================================
# EXTRACT NAME
# ==========================================================

name = "Not Found"

match = re.search(r"Name\s*:\s*(.*)", resume, re.IGNORECASE)

if match:
    name = match.group(1).strip()

else:

    lines = resume.split("\n")

    for line in lines:

        line = line.strip()

        if len(line.split()) == 2:

            if line.replace(" ", "").isalpha():

                name = line.title()

                break

# ==========================================================
# EMAIL
# ==========================================================

email = "Not Found"

match = re.search(r"\S+@\S+", file.read() if False else open("resume.txt","r",encoding="utf-8").read())

if match:
    email = match.group()

# ==========================================================
# PHONE
# ==========================================================

phone = "Not Found"

text = open("resume.txt","r",encoding="utf-8").read()

match = re.search(r"\+?\d[\d -]{8,}\d", text)

if match:
    phone = match.group()

# ==========================================================
# ORGANIZATION
# ==========================================================

organization = "Not Found"

companies = [

    "Google",
    "Microsoft",
    "Amazon",
    "Apple",
    "Meta",
    "Infosys",
    "TCS",
    "IBM",
    "Oracle",
    "Wipro"

]

for company in companies:

    if company.lower() in resume.lower():

        organization = company

        break

if organization == "Not Found":

    for ent in doc.ents:

        if ent.label_ == "ORG":

            organization = ent.text

            break

# ==========================================================
# LOCATION
# ==========================================================

location = "Not Found"

cities = [

    "Bangalore",
    "Delhi",
    "Mumbai",
    "Hyderabad",
    "Pune",
    "Chennai",
    "Lucknow",
    "Kanpur",
    "Amethi",
    "Noida"

]

for city in cities:

    if city.lower() in resume.lower():

        location = city

        break

if location == "Not Found":

    for ent in doc.ents:

        if ent.label_ == "GPE":

            location = ent.text

            break

print("\n")
print("=" * 60)
print("BASIC INFORMATION")
print("=" * 60)

print("Name         :", name)
print("Email        :", email)
print("Phone        :", phone)
print("Organization :", organization)
print("Location     :", location)

# ==========================================================
# TECHNICAL SKILLS
# ==========================================================

skills = [

    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "TensorFlow",
    "Keras",
    "PyTorch",
    "OpenCV",
    "NumPy",
    "Pandas",
    "Scikit-learn",
    "Flask",
    "Django",
    "AWS",
    "Docker",
    "Git",
    "GitHub",
    "Linux",
    "MySQL",
    "MongoDB",
    "React",
    "Node.js"
]

resume_lower = resume.lower()

detected_skills = []

for skill in skills:

    if skill.lower() in resume_lower:

        detected_skills.append(skill)

detected_skills = sorted(set(detected_skills))

print("\n")
print("=" * 60)
print("DETECTED TECHNICAL SKILLS")
print("=" * 60)

for skill in detected_skills:
    print("•", skill)

print("\n")
print("=" * 60)
print("FINAL OUTPUT")
print("=" * 60)

print("Name         :", name)
print("Email        :", email)
print("Phone        :", phone)
print("Organization :", organization)
print("Location     :", location)

print("\nDetected Skills")

for skill in detected_skills:
    print("-", skill)