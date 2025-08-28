import spacy
#spacy is an NLP library in Python
#Helps computers understand, process, and analyze human language text.
#Think of it like a toolbox for text: tokenization,
# named entity recognition, (Detects entities -> ex: Python: Language, machine learning: FIELD)
# part-of-speech tagging etc

from pypdf import PdfReader
#Imports the PdfReader class fromPyPdf (a library to read PDF files).
# Use: To extract text form PDF Files.

import io
# Imports the io module, which provides the Python interfaces for I/O operations.
# Use: To handle and manipulate streams of data (text, binary, etc.) in memory.

#Load the spaCy NLP model
try:
    nlp = spacy.load("en_core_web_sm")
    #Loads the small English NLP model en_core_web_sm from spaCy.
    # nlp is a variable that will now hold a ready-to-use NLP pipeline
except OSError:
    print("Downloading spaCy model...")
    spacy.cli.download("en_core_web_sm")
    #In spaCy, spacy.cli is a module that contains functions
    # you normally run from the terminal/command line.
    #Downloads the NLP model. Happens only once on the sustem.
    nlp = spacy.load("en_core_web_sm")
    # Loads the model again after downloading, so we can use it immediately.
    
#The Resume Parsing Agent functions
def parse_resume_pdf_agent(pdf_file):
    '''Extracts text from the PDF files and applies NLP processing.'''
    try:
        reader = PdfReader(io.BytesIO(pdf_file.read()))
        #pdf_file.read() reads the content of the PDF file
        #io.BytesIO(...) -> Converts the bytes into an in-memory file-like object
        #Pdfreader(...) -> Creates a pdf Reader object to read pages
        text = ""
        #Intializes an empty string to store extracted text.
        for page in reader.pages:
        #loops through all pages in the pdf.
            text += page.extract_text() or ""
        #page.extract_text() -> Extracts text from the current page.
        #or "" -> Ensures that if extraction fails, we add an empty string instead of None.
        #text += ... -> Appends extracted text to the text variable.
        return text# Returns all extracted text from the PDF.
    except Exception as e:
        return f"Error extracting text: {e}"
    
    
def parse_resume_txt_agent(txt_file):
    '''Extracts text from a TXT file and applies NLP processing.'''
    return txt_file.getvalue().decode("utf-8")
    # txt_file.getvalue() -> Gets the entire content of the TXT file.
    # .decode("utf-8") -> Decodes the bytes to a string using UTF-8 encoding.
    # Returns the decode text content.
    
# The skill Extraction Agent function
def extract_skills_agent(text):
    """Extracts skills from the text using a pre-defined list."""
    skills_list = [
        "python", "r", "sql", "pandas", "numpy", "scikit-learn", "tableau",
        "power bi", "statistics", "data cleaning", "java", "machine learning",
        "nip", "flask", "django", "fastapi", "git", "docker", "blockchain",
        "web development", "backend", "data analyst", "predictive modeling"
    ]
    # A list of predefined skills to lool for in the resume.
    
    doc = nlp(text.lower())
    #Converts text to lowercase -> text.lower()
    #passes it to nlp(...) -> spaCy breaks the text into tokens, sentence, etc.
    found_skills = {token.text for token in doc if token.text in skills_list}
    #Set comprehension:
    #Loops over each token in the text.
    #If token is in the skills_list, include it in found_skills.
    #{...} -> Creates a set {unique skills only}
    return found_skills 
    # Returns the set of skills found in the resume
    
# The Candidate Information Agent function
def get_candidate_name_agent(resume_text):
    """Extracts a simple name from the first few lines of the text."""
    lines = resume_text.strip().split('\n')
    #.strip() -> removes loading/trailing whitespace.
    #.split('\n') -> splits the text into a list of lines.
    if lines:
    #Checks if the list is not empty.
        return lines[0].strip()
        # Returns the first line as the candidate's name. (removing extra spaces)
    return "Unknown Candidate"
    # If no lines found, return a default name.
    
# The Scoring & Ranking Agent function
def calculate_score_agent(resume_skills, job_skills):
    """Calculates a match score based on shared skills."""
    if not job_skills:
        return 0.0
        # If job_skills is empty, return 0 score (avoids division by zero).
        
    matching_skills = resume_skills.intersection(job_skills)
    #Finds common skills between resume and job requirements.
    score = (len(matching_skills) / len(job_skills)) * 100
    # Percentage match = (Number of matching skills / Total job skills) * 100
    return round(score, 2)
    # Returns the final score rounded to 2 decimal places.
    
# Summary:
# 1) Imports -> bring in libraries for NLP and PDF handling.
# 2) spaCy -> Used for NLP tasks like tokenization and named entity recognition.
# 3) PDF Handling -> Extracting text from PDF resumes.
# 4) Skill Extraction -> Identifying relevant skills from resumes.
# 5) Candidate Information -> Extracting candidate details.
# 6) Scoring & Ranking -> Evaluating resume fit for job descriptions.
