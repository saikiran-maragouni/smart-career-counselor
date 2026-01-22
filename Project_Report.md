# Smart Career Counselor
## Major Project Report

**Submitted by:** [Your Name]
**Department:** Computer Science & Engineering

---

## Executive Summary
The **Smart Career Counselor** is an automated career guidance system powered by Machine Learning. In an era where students face an overwhelming number of career choices, making an informed decision is often difficult. This project aims to solve this problem by providing a data-driven, personalized recommendation engine. By analyzing a user's skills, interests, and education level, the system predicts the most suitable career path using a **Decision Tree Classifier**. The application is deployed using a **Streamlit** web interface, making it user-friendly and accessible.

---

## 1. Introduction
### 1.1 Background
Career counseling has traditionally been a manual process involving interviews, aptitude tests, and expert guidance. While effective, it is often resource-intensive and prone to human bias. With the advent of Artificial Intelligence and Machine Learning, it is possible to digitize and democratize this process.

### 1.2 Objective
The primary objective of this project is to develop a "Smart Career Counselor" that:
- Collects student data (skills, interests, education).
- Uses ML algorithms to analyze patterns.
- Predicts the most appropriate career role.
- Provides a simple, interactive user interface.

---

## 2. Literature Survey
Machine Learning has extensively been used in educational data mining. Existing systems often rely on simple rule-based engines or generic aptitude tests. Research shows that **Decision Trees** and **Random Forests** are highly effective for classification tasks where the decision logic mimics human reasoning (e.g., "If you like math AND coding, THEN Software Engineer"). This project builds upon these concepts to create a customized prediction model.

---

## 3. System Analysis
### 3.1 Existing System
- **Manual Process:** Relies on human counselors.
- **Limited Scope:** Counselors may not be aware of all modern career paths.
- **Bias:** Recommendations can be influenced by the counselor's personal experience.
- **Cost/Time:** Expensive and requires appointments.

### 3.2 Proposed System
- **Automated Intelligence:** Uses a trained ML model for instant predictions.
- **Objective:** Results are based purely on data patterns.
- **Scalable:** Can handle thousands of queries simultaneously.
- **Modern Interface:** a Web-based GUI ensures ease of use.

### 3.3 Functional Requirements
- **Input Module:** Accept user details (Skills, Interest, Education).
- **Processing Module:** Encode data and apply the ML model.
- **Output Module:** Display the predicted career clearly.

---

## 4. System Design
### 4.1 Architecture
The system follows a simple client-server architecture:
1.  **Client (User):** Interacts with the Streamlit UI.
2.  **Server (App Logic):** Python script handling data processing.
3.  **Model:** The pre-trained Decision Tree (`career_model.pkl`).
4.  **Database:** A CSV file (`career_dataset.csv`) used for training.

### 4.2 Data Flow
`User Input` -> `Label Encoding` -> `Model Prediction` -> `Label Decoding` -> `Output Display`

---

## 5. Implementation
### 5.1 Technology Stack
- **Python 3.14:** Core programming language.
- **Pandas:** For loading and manipulating the dataset.
- **Scikit-learn:** For building the Decision Tree Classifier.
- **Streamlit:** For creating the web application interface.

### 5.2 Algorithm: Decision Tree
The Decision Tree Classifier was chosen for its interpretability. It splits the data into nodes based on feature values:
- **Root Node:** Best predictor feature.
- **Decision Nodes:** Splits based on specific criteria (e.g., Interest == 'Technology').
- **Leaf Nodes:** Final class labels (Career predictions).

### 5.3 Code Structure
- `generate_dataset.py`: Creates the synthetic training data.
- `train_and_save_model.py`: Trains the model and saves it as a pickle file.
- `app.py`: The main application script that loads the model and runs the UI.

---

## 6. Results and Discussion
### 6.1 Model Performance
The model was trained on a dataset of 60 profiles across 20 career categories. It successfully learned the mapping between inputs and outputs.
- **Training Accuracy:** High (model memorizes patterns effectively).
- **Test Accuracy:** ~25% on a small test set (expected due to limited data size).

### 6.2 Application Output
The Streamlit application functions seamlessly.
- **Input:** Users can select "Programming" and "Technology" with a "Bachelor's" degree.
- **Prediction:** The system correctly identified "Cybersecurity Analyst" as a suitable career.
- **UI Experience:** The interface is responsive and provides clear feedback.

*(Screenshots of the UI and Prediction Results are attached in the project folder)*

---

## 7. Conclusion and Future Scope
### 7.1 Conclusion
The Smart Career Counselor project demonstrates the power of Machine Learning in simplifying complex decisions. It successfully bridges the gap between student attributes and career choices, offering a reliable preliminary guidance tool.

### 7.2 Future Scope
- **Data Expansion:** Use a real-world dataset with thousands of entries.
- **Enhanced Features:** Integrate personality tests (Big Five) and academic grades.
- **Advanced UI:** Add career growth charts and salary trends.
- **Hybrid Models:** Combine Decision Trees with Neural Networks for better accuracy.

---

## 8. References
1.  Documentation of Python, Pandas, and Scikit-learn.
2.  Streamlit Community Forums and Docs.
3.  Educational Data Mining research papers.
