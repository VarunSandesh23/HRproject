import streamlit as st
import pandas as pd
# Brings in Pandas for working with data tables (DataFrames).

from agent_logic import (
    parse_resume_pdf_agent,
    parse_resume_txt_agent,
    extract_skills_agent,
    get_candidate_name_agent,
    calculate_score_agent
)

#Imports the functions for resume parsing, skill extraction, candidate information retrieval, and scoring.

st.set_page_config(
    page_title="Recruitment AI Agent",
    page_icon="🤖",
    layout="centered",
)

# sets up the look and feel of the streamlit app:
# page_title: Title of the web app
# page_icon: Icon displayed in the browser tab
# layout: Centered layout for the app content

st.title("Recruitment AI Agent")
st.subheader("Upload Resumes and Job Descriptions to Rank Candidates")
#Big title at the top of the app.
#substitute under it.


# ------- user Inputs ---------
job_description = st.text_area(
    "Paste the Job Description Here: ",
    height=200,
    placeholder="Enter job description..."
)
# Creates a multiline input box where the recruiter pastes the job description.
# height=200 -> makes the box tall.
# placeholder -> shows an example text before user types.

uploaded_resumes = st.file_uploader(
    "Upload Resumes (.pdf or .txt)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)
# Lets user upload resumes.
# accept_multiple_files=True -> allows uploading multiple resumes at once.


# ---- Agent Logic and Results Display ----

if st.button("Screen Candidates", use_container_width=True):
    # Creates a button: "Screen Candidates".
    # When clicked -> runs the screening logic.
    # use_container_width=True -> makes the button take the full width of the container.
    if job_description and uploaded_resumes:
        with st.spinner("Screening candidates..."):
            job_skills = extract_skills_agent(job_description)
            # Checks if both job description and resumes are provided.
            # st.spinner(...) -> shows a loading spinner while processing.
            # job_skills = extract_skills_agent(job_description)
            # Extracts skills from the job description. 
            
            candidate_results = []
            for resume_file in uploaded_resumes:
                file_extension = resume_file.name.split(".")[-1].lower()
            #candidate_results = [] -> creates an empty list to store results.
            #loops through each uploaded resume.
            #resume_file.name.split('.')[-1].lower() -> gets file extension.
                if file_extension == "pdf":
                    resume_text = parse_resume_pdf_agent(resume_file)
                elif file_extension == "txt":
                    resume_text = parse_resume_txt_agent(resume_file)
                else:
                    st.warning(f"Unsupported file type: {resume_file.name}")
                    continue
                #If PDF -> use parse_resume_pdf_agent
                #If TXT -> use parse_resume_txt_agent
                #Otherwise -> show a warning and skip file.
                
                resume_skills = extract_skills_agent(resume_text)
                score = calculate_score_agent(resume_skills, job_skills)
                # Extracts skills from resume text.
                #Calculates match score vs job description skills.
                
                candidate_results.append({
                    "Candidate Name": get_candidate_name_agent(resume_text),
                    "Match Score": score,
                    "File Name": resume_file.name,
                    "Matching Skills": ", ".join(resume_skills.intersection(job_skills))
                })
                #Adds a dictionary with candidate info into candidate_results:
                #Name
                #Score
                #File  Name
                #Matching Skills
                
        candidate_results.sort(key=lambda x: x["Match Score"], reverse=True)
        #Sorts candidates so that highest score comes first.
        
        st.success("Screening complete!")
        st.markdown("---")
        st.header('Ranking of Candidates')
        # Shows green success box.
        # Adds a divider (---).
        # Header: "Ranking of candidates".
        
        df = pd.DataFrame(candidate_results)
        st.dataframe(df, use_container_width=True)
        #Converts results into a Pandas  DataFrame.
        # Displays it on the table.
        
        st.markdown("---")
        st.header("Detailes Analysis")
        
        for candidate in candidate_results:
            st.subheader(f"Analysis for {candidate['Candidate Name']}")
            st.metric("Match Score", f"{candidate['Match Score']}%")

            st.markdown("**Matching Skills:**")
            
            if candidate['Matching Skills']:
                st.markdown(candidate['Matching Skills'])
            else:
                st.warning("No skills Match")
                
    else:
        st.warning("Please provide a job description and upload at least one resume.")
        #shows detailed breakdown for each candidate:
        #Subheader with candidate name.
        #st.metric -> displays a score metric (like a dashboard widget).
        #Matching skills are shown in a code box