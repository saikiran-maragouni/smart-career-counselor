import csv
import random

# Define possible values for each column
skills_options = [
    ["Programming", "Problem Solving", "Mathematics"],
    ["Writing", "Communication", "Research"],
    ["Leadership", "Analytics", "Communication"],
    ["Statistics", "Programming", "Data Analysis"],
    ["Communication", "Empathy", "Organization"],
    ["Design", "Creativity", "Visual Arts"],
    ["Marketing", "Communication", "Analytics"],
    ["Teaching", "Communication", "Subject Knowledge"],
    ["Finance", "Analytics", "Mathematics"],
    ["Sales", "Communication", "Persuasion"],
    ["Engineering", "Problem Solving", "Mathematics"],
    ["Healthcare", "Empathy", "Medical Knowledge"],
    ["Law", "Research", "Critical Thinking"],
    ["Project Management", "Leadership", "Organization"],
    ["Graphic Design", "Creativity", "Software Skills"],
    ["Accounting", "Mathematics", "Attention to Detail"],
    ["Counseling", "Empathy", "Communication"],
    ["Cybersecurity", "Programming", "Problem Solving"],
    ["Machine Learning", "Programming", "Statistics"],
    ["Content Creation", "Writing", "Creativity"]
]

interest_options = [
    ["Technology", "Innovation"],
    ["Arts", "Media"],
    ["Business", "Finance"],
    ["Technology", "Research"],
    ["People", "Management"],
    ["Design", "Creativity"],
    ["Marketing", "Business"],
    ["Education", "People"],
    ["Finance", "Analytics"],
    ["Business", "Sales"],
    ["Engineering", "Technology"],
    ["Healthcare", "People"],
    ["Law", "Justice"],
    ["Management", "Business"],
    ["Arts", "Design"],
    ["Finance", "Business"],
    ["Healthcare", "Counseling"],
    ["Technology", "Security"],
    ["Technology", "AI"],
    ["Media", "Content"]
]

education_levels = ["High School", "Bachelor's", "Master's", "PhD"]

careers = [
    "Software Engineer",
    "Content Writer",
    "Business Analyst",
    "Data Scientist",
    "HR Manager",
    "Graphic Designer",
    "Digital Marketing Specialist",
    "Teacher",
    "Financial Analyst",
    "Sales Manager",
    "Mechanical Engineer",
    "Nurse",
    "Lawyer",
    "Project Manager",
    "UI/UX Designer",
    "Accountant",
    "Psychologist",
    "Cybersecurity Analyst",
    "Machine Learning Engineer",
    "Social Media Manager"
]

# Create dataset
dataset = []

# Generate 60 rows (between 50-80)
for i in range(60):
    # Pick a random career and corresponding skills/interests
    career_index = i % len(careers)
    career = careers[career_index]
    skills = ", ".join(skills_options[career_index])
    interest = ", ".join(interest_options[career_index])
    
    # Randomly assign education level with some logic
    if career in ["Data Scientist", "Machine Learning Engineer", "Psychologist", "Lawyer"]:
        education = random.choice(["Master's", "PhD"])
    elif career in ["Teacher", "Nurse", "Accountant"]:
        education = random.choice(["Bachelor's", "Master's"])
    else:
        education = random.choice(education_levels)
    
    dataset.append({
        "skills": skills,
        "interest": interest,
        "education_level": education,
        "career": career
    })

# Add some variation to make it more realistic
for row in dataset:
    # Randomly add or remove a skill occasionally
    if random.random() > 0.7:
        extra_skills = ["Teamwork", "Time Management", "Critical Thinking", "Adaptability"]
        row["skills"] += ", " + random.choice(extra_skills)

# Write to CSV
with open('career_dataset.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['skills', 'interest', 'education_level', 'career']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerows(dataset)

print(f"Dataset created successfully with {len(dataset)} rows!")
print("File saved as: career_dataset.csv")
