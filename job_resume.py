from google import genai
import streamlit as st
client = genai.Client(api_key="................................")
st.title("📄 Resume Builder")
name = st.text_input("Full Name")
email=st.text_input("Email")
education = st.text_area("Education")
phone_no=st.text_input("Phone no.")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
experience=st.text_area("Experience")
career_objective = st.text_area("Career Objective")
job_description=st.text_area("Enter your Job Description")
if st.button("View Job-Specific Resume"):
        resume_data = f"""
        Name: {name}
        Email:{email}
        Education: {education}
        Phone no.:{phone_no}
        Skills: {skills}
        Projects: {projects}
        Experience:{experience}
        Career Objective: {career_objective}
        
        """
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
        """
       Build Job-Specific resume with a short summary
       Remove extra or unimportant details
       In short way (line by line)
       Remove extra description or explanation
        """,
        resume_data
        ]
    )
        st.subheader("📝 AI-Generated Resume")
        st.success(response.text)
             
else:
    if name.strip() == "" or education.strip() == "" or skills.strip() == "":
        st.warning("Please fill at least Name, Education, and Skills")
