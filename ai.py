import os
import json

from dotenv import load_dotenv

from google import genai


load_dotenv()



client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)





# =====================================
# AI Resume Improvement
# =====================================


def improve_resume(data):


    prompt = f"""

You are a professional resume expert.

Analyze this resume and improve it for job applications.


Name:
{data['name']}


Summary:
{data['summary']}


Education:
{data['education']}


Skills:
{data['skills']}


Projects:
{data['projects']}


Experience:
{data['experience']}



Return ONLY JSON.


Format:


{{
"summary":"Improved professional summary",

"skills":"Improved skills",

"projects":"Improved projects",

"experience":"Improved experience",

"score":85,

"strengths":"point 1\\npoint 2\\npoint 3",

"suggestions":"point 1\\npoint 2\\npoint 3"
}}


"""


    try:


        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt

        )


        result = response.text

        print("\n========== GEMINI RESPONSE ==========")
        print(result)
        print("=====================================\n")
 
        result = result.replace("```json", "").replace("```", "").strip()

        data = json.loads(result)

        print("\n========== PARSED JSON ==========")
        print(data)
        print("=================================\n")

        return data  



    except Exception as e:


        print(
            "AI RESUME ERROR:",
            e
        )


        return None







# =====================================
# AI Job Matching System
# =====================================


def analyze_job_match(resume_text, job_description):


    prompt = f"""


You are an AI recruitment expert.


Compare the candidate resume with the job description.


Resume:

{resume_text}



Job Description:

{job_description}



Analyze:


1. Matching skills

2. Missing skills

3. Job compatibility score

4. Improvement suggestions



Return ONLY JSON.


Format:


{{
"match_score":85,

"matched_skills":"Python\\nFlask\\nHTML\\nCSS",

"missing_skills":"Docker\\nAWS\\nREST API",

"suggestions":"Learn Docker and cloud deployment"
}}



"""


    try:


        response = client.models.generate_content(


            model="gemini-2.5-flash",


            contents=prompt


        )



        result = response.text



        result = result.replace(
            "```json",
            ""
        ).replace(
            "```",
            ""
        )



        return json.loads(result)




    except Exception as e:


        print(
            "AI JOB MATCH ERROR:",
            e
        )


        return None

def analyze_ats(resume_text):


    prompt = f"""

You are an ATS resume analyzer.

Analyze this resume:

{resume_text}


Return ONLY JSON.


Format:


{{
"ats_score":85,

"keywords":
"Python, Flask, SQL, REST API",

"missing_keywords":
"Docker, AWS",

"suggestions":
"Add project metrics and API experience"
}}

"""


    try:


        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt

        )


        result=response.text


        result=result.replace(
            "```json",
            ""
        ).replace(
            "```",
            ""
        )


        return json.loads(result)



    except Exception as e:


        print(
            "ATS ERROR:",
            e
        )


        return None

def generate_interview_questions(
    resume_data,
    job_description
):

    prompt = f"""
You are an expert technical interviewer.

Based on the following resume and job description, generate exactly 10 interview questions and professional sample answers.

Resume

Name:
{resume_data["name"]}

Summary:
{resume_data["summary"]}

Education:
{resume_data["education"]}

Skills:
{resume_data["skills"]}

Projects:
{resume_data["projects"]}

Experience:
{resume_data["experience"]}

Job Description:
{job_description}

Return ONLY JSON.

{{
    "questions":[
        "Question 1",
        "Question 2",
        "Question 3",
        "Question 4",
        "Question 5",
        "Question 6",
        "Question 7",
        "Question 8",
        "Question 9",
        "Question 10"
    ],

    "answers":[
        "Answer 1",
        "Answer 2",
        "Answer 3",
        "Answer 4",
        "Answer 5",
        "Answer 6",
        "Answer 7",
        "Answer 8",
        "Answer 9",
        "Answer 10"
    ]
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        result = response.text

        result = result.replace("```json", "")
        result = result.replace("```", "")

        data = json.loads(result)

        return {

            "questions": "||".join(
                data.get("questions", [])
            ),

            "answers": "||".join(
                data.get("answers", [])
            )

        }

    except Exception as e:

        print("INTERVIEW AI ERROR:", e)

        return {
            "questions": "",
            "answers": ""
        }

def career_chat(resume_data, question):

    prompt = f"""
You are an expert career coach and resume advisor.

Use ONLY the information below to answer the user's question.

Resume

Name:
{resume_data["name"]}

Summary:
{resume_data["summary"]}

Education:
{resume_data["education"]}

Skills:
{resume_data["skills"]}

Projects:
{resume_data["projects"]}

Experience:
{resume_data["experience"]}

Question:
{question}

Give a detailed, professional answer.
Do not return JSON.
Return plain text only.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        print("CAREER CHAT ERROR:", e)

        return "Sorry, I couldn't generate a response right now."


def generate_portfolio(resume_data):

    prompt = f"""
You are an expert web developer.

Generate professional portfolio website content from this resume.

Name:
{resume_data["name"]}

Summary:
{resume_data["summary"]}

Education:
{resume_data["education"]}

Skills:
{resume_data["skills"]}

Projects:
{resume_data["projects"]}

Experience:
{resume_data["experience"]}

Return ONLY JSON.

{{
"name":"",
"title":"Python Developer",
"about":"",
"skills":"",
"projects":"",
"experience":"",
"education":""
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        result = response.text

        result = result.replace("```json", "")
        result = result.replace("```", "")

        return json.loads(result)

    except Exception as e:

        print("PORTFOLIO ERROR:", e)

        return {
            "name": resume_data["name"],
            "title": "Professional",
            "about": resume_data["summary"],
            "skills": resume_data["skills"],
            "projects": resume_data["projects"],
            "experience": resume_data["experience"],
            "education": resume_data["education"]
        }

def generate_cover_letter(resume_data, job_description):

    prompt = f"""

You are a professional HR recruiter.

Write a professional cover letter.

Resume:

Name:
{resume_data['name']}

Summary:
{resume_data['summary']}

Education:
{resume_data['education']}

Skills:
{resume_data['skills']}

Projects:
{resume_data['projects']}

Experience:
{resume_data['experience']}

Job Description:

{job_description}

Requirements

Write:

Professional greeting

Introduction

Why candidate fits

Skills

Projects

Professional ending

Return ONLY the cover letter.

"""

    try:

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt

        )

        return response.text

    except Exception as e:

        print(e)

        return ""

def calculate_completion(resume):

    total = 10
    completed = 0

    fields = [

        resume.full_name,
        resume.email,
        resume.summary,
        resume.education,
        resume.skills,
        resume.projects,
        resume.experience,
        resume.profile_photo,
        resume.job_description,
        resume.cover_letter

    ]

    for field in fields:

        if field and str(field).strip():

            completed += 1

    return int((completed / total) * 100)