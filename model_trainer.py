import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import pickle

print("Training and saving the model...")

# Load the dataset
df = pd.read_csv('career_dataset.csv')

# Encode categorical features
le_skills = LabelEncoder()
le_interest = LabelEncoder()
le_education = LabelEncoder()
le_career = LabelEncoder()

df['skills_encoded'] = le_skills.fit_transform(df['skills'])
df['interest_encoded'] = le_interest.fit_transform(df['interest'])
df['education_encoded'] = le_education.fit_transform(df['education_level'])
df['career_encoded'] = le_career.fit_transform(df['career'])

# Prepare features and target
X = df[['skills_encoded', 'interest_encoded', 'education_encoded']].values
y = df['career_encoded'].values

# Train the model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
dt_classifier = DecisionTreeClassifier(random_state=42, max_depth=10)
dt_classifier.fit(X_train, y_train)

# Save the model and encoders
with open('career_model.pkl', 'wb') as f:
    pickle.dump(dt_classifier, f)

with open('encoders.pkl', 'wb') as f:
    pickle.dump({
        'skills': le_skills,
        'interest': le_interest,
        'education': le_education,
        'career': le_career
    }, f)

print("✓ Model saved as 'career_model.pkl'")
print("✓ Encoders saved as 'encoders.pkl'")
print("✓ Ready for Streamlit app!")
