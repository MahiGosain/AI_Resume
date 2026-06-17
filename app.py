import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.set_page_config(page_title="AI Resume Builder")

st.title("🤖 AI Resume Builder")

st.write("Enter your details and generate a professional resume.")

name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")

education = st.text_area("Education")

skills = st.text_area(
    "Skills",
    placeholder="Python, Machine Learning, SQL..."
)

experience = st.text_area(
    "Experience",
    placeholder="Describe your work experience..."
)

certifications = st.text_area(
    "Certifications",
    placeholder="AWS, Google Cloud..."
)

if st.button("Generate Resume"):

    prompt = f"""
    Create a professional ATS-friendly resume.

    Name: {name}
    Email: {email}
    Phone: {phone}

    Education:
    {education}

    Skills:
    {skills}

    Experience:
    {experience}

    Certifications:
    {certifications}

    Format the resume professionally with:
    1. Summary
    2. Education
    3. Skills
    4. Experience
    5. Certifications
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        resume = response.choices[0].message.content

        st.success("Resume Generated Successfully!")

        st.text_area(
            "Generated Resume",
            resume,
            height=500
        )

        st.download_button(
            label="Download Resume",
            data=resume,
            file_name="resume.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Error: {e}")