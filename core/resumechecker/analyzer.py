import pdfplumber
import spacy
from groq import Groq
import json
import re
from django.conf import settings

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text.strip()

def analyze_resume_llm(resume_text: str, job_description: str) -> dict:
    prompt = f"""
        You are an AI assistant that analyzes resume for a software engineering job application.
        Given a resume and a job description, extract the following information details:

        1. Identify all skills mentioned in the resume.
        2. Calculate the total years of experience.
        3. Categories the projects based on the domain (e.g, AI, Web Development, Cloud, etc).
        4. Rank the resume relevance to the job description on a scale of 0 to 100.

        Resume:
        {resume_text}

        Job Description:
        {job_description}

        Provide the output in valid JSON format with this structure:
        {{
            "rank" : "<percentage>",
            "skills" : ["skill","skill2",.....],
            "total_experience" : "<number of years>",
            "project_category" : ["category1","category2",.....]
        }}
        """
    try:
        client = Groq(api_key=settings.GROQ_API_KEY)
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[{'role': 'user', 'content': prompt}],
            temperature=0.7
        )
        result = response.choices[0].message.content
        print("Groq API raw result:", repr(result))
        if not result:
            print("Groq API returned empty result")
            return None
        # Extract JSON from Markdown code block if present
        match = re.search(r"```json\s*(\{[\s\S]*?\})\s*```", result)
        if match:
            json_str = match.group(1)
        else:
            # Fallback: try to find the first {...} block
            match = re.search(r"(\{[\s\S]*\})", result)
            json_str = match.group(1) if match else result
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
            print("Raw JSON string:", repr(json_str))
            return None
    except Exception as e:
        print(e)
        import sys, os
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print(exc_type, fname, exc_tb.tb_lineno)
        return None  # Ensure function returns None on exception

def process_resume(pdf_path, job_description):
    try:
        resume_text = extract_text_from_pdf(pdf_path)
        data = analyze_resume_llm(resume_text, job_description)
        return data
    except Exception as e:
        print(e)
        return None