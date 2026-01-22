import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

# Open file to write results
output_file = open('model_results.txt', 'w', encoding='utf-8')

def print_both(text):
    """Print to console and file"""
    print(text)
    output_file.write(text + '\n')

# Load the dataset
print_both("="*60)
print_both("SMART CAREER COUNSELOR - DECISION TREE CLASSIFIER")
print_both("="*60)
print_both("\nLoading dataset...")
df = pd.read_csv('career_dataset.csv')
print_both(f"✓ Dataset loaded: {len(df)} rows")

# Display first few rows
print_both("\nFirst 5 rows of dataset:")
print_both(df.head(5).to_string())

# Basic preprocessing
print_both("\n" + "="*60)
print_both("PREPROCESSING")
print_both("="*60)

# Encode categorical features
le_skills = LabelEncoder()
le_interest = LabelEncoder()
le_education = LabelEncoder()
le_career = LabelEncoder()

df['skills_encoded'] = le_skills.fit_transform(df['skills'])
df['interest_encoded'] = le_interest.fit_transform(df['interest'])
df['education_encoded'] = le_education.fit_transform(df['education_level'])
df['career_encoded'] = le_career.fit_transform(df['career'])

# Prepare features (X) and target (y)
X = df[['skills_encoded', 'interest_encoded', 'education_encoded']].values
y = df['career_encoded'].values

print_both(f"✓ Features shape: {X.shape}")
print_both(f"✓ Target shape: {y.shape}")
print_both(f"✓ Number of unique careers: {len(le_career.classes_)}")

# Train-test split (80% train, 20% test)
print_both("\n" + "="*60)
print_both("TRAIN-TEST SPLIT")
print_both("="*60)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print_both(f"✓ Training set: {len(X_train)} samples ({len(X_train)/len(X)*100:.1f}%)")
print_both(f"✓ Test set: {len(X_test)} samples ({len(X_test)/len(X)*100:.1f}%)")

# Build Decision Tree classifier
print_both("\n" + "="*60)
print_both("MODEL TRAINING")
print_both("="*60)
print_both("Training Decision Tree classifier...")
dt_classifier = DecisionTreeClassifier(random_state=42, max_depth=10)
dt_classifier.fit(X_train, y_train)
print_both("✓ Model trained successfully!")

# Make predictions
y_pred = dt_classifier.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print_both("\n" + "="*60)
print_both("MODEL PERFORMANCE")
print_both("="*60)
print_both(f"Accuracy: {accuracy * 100:.2f}%")
print_both(f"Correct predictions: {sum(y_test == y_pred)}/{len(y_test)}")

# Show test predictions
print_both("\nTest Set Predictions (first 10):")
print_both("-" * 60)
for i in range(min(10, len(y_test))):
    actual = le_career.inverse_transform([y_test[i]])[0]
    predicted = le_career.inverse_transform([y_pred[i]])[0]
    match = "✓" if y_test[i] == y_pred[i] else "✗"
    print_both(f"{match} Actual: {actual:25s} | Predicted: {predicted}")

# Simple prediction examples
print_both("\n" + "="*60)
print_both("PREDICTION EXAMPLES")
print_both("="*60)

# Example 1: Software Engineer profile
print_both("\nExample 1:")
print_both("-" * 40)
example_skills = "Programming, Problem Solving, Mathematics"
example_interest = "Technology, Innovation"
example_education = "Bachelor's"

skills_enc = le_skills.transform([example_skills])[0]
interest_enc = le_interest.transform([example_interest])[0]
education_enc = le_education.transform([example_education])[0]

example_input = [[skills_enc, interest_enc, education_enc]]
prediction = dt_classifier.predict(example_input)
predicted_career = le_career.inverse_transform(prediction)[0]

print_both(f"Skills: {example_skills}")
print_both(f"Interest: {example_interest}")
print_both(f"Education: {example_education}")
print_both(f"→ Predicted Career: {predicted_career}")

# Example 2: Different profile
print_both("\nExample 2:")
print_both("-" * 40)
example_skills_2 = "Writing, Communication, Research"
example_interest_2 = "Arts, Media"
example_education_2 = "Bachelor's"

skills_enc_2 = le_skills.transform([example_skills_2])[0]
interest_enc_2 = le_interest.transform([example_interest_2])[0]
education_enc_2 = le_education.transform([example_education_2])[0]

example_input_2 = [[skills_enc_2, interest_enc_2, education_enc_2]]
prediction_2 = dt_classifier.predict(example_input_2)
predicted_career_2 = le_career.inverse_transform(prediction_2)[0]

print_both(f"Skills: {example_skills_2}")
print_both(f"Interest: {example_interest_2}")
print_both(f"Education: {example_education_2}")
print_both(f"→ Predicted Career: {predicted_career_2}")

# Example 3: Healthcare profile
print_both("\nExample 3:")
print_both("-" * 40)
example_skills_3 = "Healthcare, Empathy, Medical Knowledge"
example_interest_3 = "Healthcare, People"
example_education_3 = "Master's"

skills_enc_3 = le_skills.transform([example_skills_3])[0]
interest_enc_3 = le_interest.transform([example_interest_3])[0]
education_enc_3 = le_education.transform([example_education_3])[0]

example_input_3 = [[skills_enc_3, interest_enc_3, education_enc_3]]
prediction_3 = dt_classifier.predict(example_input_3)
predicted_career_3 = le_career.inverse_transform(prediction_3)[0]

print_both(f"Skills: {example_skills_3}")
print_both(f"Interest: {example_interest_3}")
print_both(f"Education: {example_education_3}")
print_both(f"→ Predicted Career: {predicted_career_3}")

print_both("\n" + "="*60)
print_both("✓ Career prediction model completed successfully!")
print_both("="*60)
print_both(f"\nFull results saved to: model_results.txt")

output_file.close()
print("\n✓ Results saved to model_results.txt")
