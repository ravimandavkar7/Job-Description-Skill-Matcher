import streamlit as st

st.title("Job Description Skill Matcher")

st.write("Enter Your Skill")

# Input fields
My_skill=st.text_area('enter your skill comma separated')

st.write("Enter Job Description")
job_description=st.text_area('enter your job description')

My_skill=[My_skill.strip().lower() for My_skill in My_skill.split(",")]

match_skill=[]

if st.button("Check Job Match"):
    job_description=job_description.lower()	
    for skill in My_skill:
        if skill in job_description:
            match_skill.append(skill)

    
    
    if len(match_skill)>2:
        st.success('Congragulation Profile is match')
        st.subheader('Matched Skill')
        st.write(match_skill)
    else:
        st.success('oh sorry your profile is not matched')