# 🎓 Smart Career Counselor

A machine learning-powered web application that provides personalized career recommendations based on skills, interests, and education level.

## 📋 Project Overview

This project uses a **Decision Tree Classifier** to predict suitable career paths for students based on:
- **Skills**: Technical and soft skills
- **Interests**: Areas of interest (Technology, Arts, Business, etc.)
- **Education Level**: Highest education completed

## 🚀 Features

- ✅ Interactive web interface built with Streamlit
- ✅ Real-time career predictions using Machine Learning
- ✅ 20 different career recommendations
- ✅ User-friendly dropdown selections
- ✅ Profile summary display
- ✅ Sidebar with career information

## 📁 Project Structure

```
ashwanth_MP/
├── career_dataset.csv              # Training dataset (60 rows, 20 careers)
├── dataset_generator.py            # Script to generate the dataset
├── model_trainer.py                # Train and save the ML model
├── app.py                          # Streamlit web application
├── career_model.pkl                # Trained Decision Tree model
├── encoders.pkl                    # Label encoders for features
├── cli_demo.py                     # Standalone prediction script (CLI)
├── model_results.txt               # Model performance results
├── Presentation_Content.md         # Content for Project Presentation
├── Project_Report.md               # Content for Project Report
└── screenshots/                    # Project screenshots
```

## 🛠️ Installation

1. **Install Python** (if not already installed)
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to add Python to PATH

2. **Install required packages**
   ```bash
   py -m pip install pandas scikit-learn streamlit
   ```

## 🎯 Usage

### Option 1: Run the Streamlit App (Recommended)

1. **Train and save the model** (first time only):
   ```bash
   py model_trainer.py
   ```

2. **Run the Streamlit app**:
   ```bash
   py -m streamlit run app.py
   ```

3. **Open your browser** and go to:
   ```
   http://localhost:8501
   ```

4. **Use the app**:
   - Select your skills from the dropdown
   - Select your interests
   - Select your education level
   - Click "Get Career Recommendation"
   - View your personalized career prediction!

### Option 2: Run Standalone Prediction Script

```bash
py cli_demo.py
```

This will show model training, accuracy, and example predictions in the terminal.

## 📊 Dataset Information

- **Total Rows**: 60
- **Features**: 3 (skills, interest, education_level)
- **Target**: career (20 unique careers)
- **Train-Test Split**: 80-20

### Available Careers:
- Software Engineer
- Data Scientist
- Content Writer
- Business Analyst
- HR Manager
- Graphic Designer
- Digital Marketing Specialist
- Teacher
- Financial Analyst
- Sales Manager
- Mechanical Engineer
- Nurse
- Lawyer
- Project Manager
- UI/UX Designer
- Accountant
- Psychologist
- Cybersecurity Analyst
- Machine Learning Engineer
- Social Media Manager

## 🧪 Model Performance

- **Algorithm**: Decision Tree Classifier
- **Max Depth**: 10
- **Training Accuracy**: Varies based on train-test split
- **Test Accuracy**: ~25% (due to small dataset size)

### Note on Accuracy
The current accuracy is limited due to:
- Small dataset (60 rows for 20 careers)
- Limited features (only 3 input features)
- To improve: increase dataset size to 500+ rows and add more features

## 🎨 App Preview

The Streamlit app features:
- **Clean, modern interface** with intuitive dropdowns
- **Sidebar** with app information and career list
- **Real-time predictions** with visual feedback
- **Profile summary** showing selected inputs
- **Helpful tips** for users

## 🔧 Technologies Used

- **Python 3.14**
- **Pandas**: Data manipulation
- **Scikit-learn**: Machine Learning (Decision Tree)
- **Streamlit**: Web application framework
- **Pickle**: Model serialization

## 📝 Example Usage

**Input:**
- Skills: Programming, Problem Solving, Mathematics
- Interest: Technology, Innovation
- Education: Bachelor's

**Output:**
- Predicted Career: **Cybersecurity Analyst**

## 🚀 Future Improvements

1. Expand dataset to 500+ rows
2. Add more features (aptitude scores, personality traits)
3. Implement Random Forest or XGBoost for better accuracy
4. Add course recommendations
5. Include salary predictions
6. Add visualization of career growth paths

## 👨‍💻 Author

Created for the Smart Career Counselor Major Project

## 📄 License

This project is for educational purposes.
