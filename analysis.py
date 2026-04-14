import os

from dotenv import load_dotenv

load_dotenv()


import streamlit as st
import google.generativeai as genai

from pdf import extract_text # method in pdf.py file


key = os.getenv('GOOGLE_API_KEY')

genai.configure(api_key=key)

model = genai.GenerativeModel('gemini-2.5-flash-lite')



def analyze_resume(pdf_doc, job_des):
    
    if pdf_doc is not None:
        pdf_text = extract_text(pdf_doc)
        st.write(f'Text extract successfully ✅')
        
    else:
        st.warning('Errir !! Drop the file in PDF format ⟳')
        
    ats_score = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                       and provide ATS score
                                       on scale of 0 to 100.
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    probability_score = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                    
                                       and provide the probability to get
                                       short listed for the given Job description
                                       scale of 0 to 100.
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    goodness_fit = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                       and provide the goodness_fit to get
                                       short listed for the given Job description.
                                       If yse provide the details and If no, provide the explanation.
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    skill_match = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                       and give match 
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    missing_keywords = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                       and provide the missing_keywords to get
                                       short listed for the given Job description.
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    swot = model.generate_content(f'''Compare the given pdf {pdf_text}
                                       and givenjob description {job_des}
                                       and perform SWOT analysis
                                       
                                       Generat the results in bullet points
                                       (maximum 5 points)''')
    
    return{st.write(ats_score.text),
           st.write(probability_score.text),
           st.write(goodness_fit.text),
           st.write(skill_match.text),
           st.write(missing_keywords.text),
           st.write(swot.text)}