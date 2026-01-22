import streamlit as st
import pickle
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Smart Career Counselor",
    page_icon="🎓",
    layout="centered"
)

# Load the model and encoders
@st.cache_resource
def load_model_and_encoders():
    with open('career_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('encoders.pkl', 'rb') as f:
        encoders = pickle.load(f)
    return model, encoders

model, encoders = load_model_and_encoders()

# Title and description
st.title("🎓 Smart Career Counselor")
st.markdown("### Get personalized career recommendations based on your skills, interests, and education!")
st.markdown("---")

# Get unique options from encoders
skills_options = list(encoders['skills'].classes_)
interest_options = list(encoders['interest'].classes_)
education_options = list(encoders['education'].classes_)

# Create input form
st.subheader("📝 Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    skills = st.selectbox(
        "Select Your Skills",
        options=skills_options,
        help="Choose the skill set that best matches your abilities"
    )

with col2:
    interest = st.selectbox(
        "Select Your Interests",
        options=interest_options,
        help="Choose your primary area of interest"
    )

education = st.selectbox(
    "Select Your Education Level",
    options=education_options,
    help="Choose your highest education level"
)

st.markdown("---")

# Predict button
if st.button("🔮 Get Career Recommendation", type="primary", use_container_width=True):
    # Encode inputs
    skills_encoded = encoders['skills'].transform([skills])[0]
    interest_encoded = encoders['interest'].transform([interest])[0]
    education_encoded = encoders['education'].transform([education])[0]
    
    # Make prediction
    input_data = [[skills_encoded, interest_encoded, education_encoded]]
    prediction = model.predict(input_data)
    predicted_career = encoders['career'].inverse_transform(prediction)[0]
    
    # Display result
    st.success("### 🎯 Recommended Career Path")
    st.markdown(f"## **{predicted_career}**")
    
    # Show input summary
    st.markdown("---")
    st.subheader("📊 Your Profile Summary")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Skills", skills.split(',')[0])
    
    with col2:
        st.metric("Interest", interest.split(',')[0])
    
    with col3:
        st.metric("Education", education)
    
    st.markdown("---")
    st.info("💡 **Tip**: This recommendation is based on a machine learning model trained on career data. Consider it as guidance along with your personal preferences and goals!")

# Sidebar with additional info
st.sidebar.title("ℹ️ About")
st.sidebar.info(
    """
    **Smart Career Counselor** uses Machine Learning 
    (Decision Tree Classifier) to provide personalized 
    career recommendations.
    
    **How it works:**
    1. Enter your skills, interests, and education
    2. Click 'Get Career Recommendation'
    3. Receive AI-powered career guidance
    
    **Dataset**: 60 career profiles across 20 different careers
    """
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 Available Careers")
careers = sorted(list(encoders['career'].classes_))
for career in careers:
    st.sidebar.markdown(f"• {career}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Built with ❤️ using Streamlit & Scikit-learn"
    "</div>",
    unsafe_allow_html=True
)
