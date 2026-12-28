from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    send_file
)

from pdf_generator import generate_resume_pdf

import os
import tempfile
import uuid
import json

from werkzeug.utils import secure_filename

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from dotenv import load_dotenv

from ai import (
    improve_resume,
    analyze_job_match,
    analyze_ats,
    generate_cover_letter,
    generate_interview_questions,
    career_chat,
    generate_portfolio,
    calculate_completion,
)

from models import db, User, Resume, ResumeHistory



# Load environment variables

load_dotenv()



app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Database

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False



# Secret Key

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "your_secret_key"
)



# Initialize Database

db.init_app(app)



# Login Manager

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

# -----------------------------
# Resume Completion Function
# -----------------------------
def calculate_completion(resume):

    total = 8
    filled = 0

    if resume.summary:
        filled += 1

    if resume.education:
        filled += 1

    if resume.skills:
        filled += 1

    if resume.projects:
        filled += 1

    if resume.experience:
        filled += 1

    if resume.profile_photo:
        filled += 1

    if resume.cover_letter:
        filled += 1

    if resume.job_description:
        filled += 1

    return int((filled / total) * 100)

@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))



# Create Tables

with app.app_context():

    db.create_all()





# ==========================
# Home
# ==========================


@app.route("/")
def home():

    return render_template(
        "index.html"
    )





# ==========================
# Login
# ==========================


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":


        email = request.form["email"]

        password = request.form["password"]



        user = User.query.filter_by(
            email=email
        ).first()



        if user and user.password == password:

            login_user(user)

            return redirect(
                url_for("dashboard")
            )


        return "Invalid Email or Password"



    return render_template(
        "login.html"
    )





# ==========================
# Register
# ==========================


@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":


        name = request.form["name"]

        email = request.form["email"]

        password = request.form["password"]



        existing_user = User.query.filter_by(
            email=email
        ).first()



        if existing_user:

            return "Email already registered"



        user = User(

            name=name,

            email=email,

            password=password

        )



        db.session.add(user)

        db.session.commit()



        return redirect(
            url_for("login")
        )



    return render_template(
        "register.html"
    )





# ==========================
# Dashboard
# ==========================


@app.route("/dashboard")
@login_required
def dashboard():


    resumes = Resume.query.filter_by(

        user_id=current_user.id

    ).order_by(

        Resume.id.desc()

    ).all()



    return render_template(

        "dashboard.html",

        resumes=resumes

    )





# ==========================
# Logout
# ==========================


@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        url_for("login")
    )





# ==========================
# Create Resume
# ==========================

@app.route("/create_resume", methods=["GET", "POST"])
@login_required
def create_resume():

    if request.method == "POST":


    

        # -----------------------------
        # Read Form Data
        # -----------------------------

        full_name = request.form["name"]
        email = request.form["email"]
        summary = request.form["summary"]
        education = request.form["education"]
        skills = request.form["skills"]
        projects = request.form["projects"]
        experience = request.form["experience"]
        template = request.form["template"]

        job_description = request.form.get(
            "job_description",
            ""
        )

        # -----------------------------
        # Upload Profile Photo
        # -----------------------------

        profile_photo = ""

        if "profile_photo" in request.files:

            file = request.files["profile_photo"]

            if file and file.filename != "":

                filename = secure_filename(file.filename)

                extension = os.path.splitext(filename)[1]

                unique_name = f"{uuid.uuid4()}{extension}"

                save_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    unique_name
                )

                file.save(save_path)

                profile_photo = unique_name

        # -----------------------------
        # Resume Dictionary
        # -----------------------------

        resume_data = {

            "name": full_name,
            "summary": summary,
            "education": education,
            "skills": skills,
            "projects": projects,
            "experience": experience

        }

        # -----------------------------
        # AI Resume Improvement
        # -----------------------------

        ai_result = improve_resume(resume_data)

        if ai_result:

            summary = ai_result.get("summary", summary)

            skills = ai_result.get("skills", skills)

            projects = ai_result.get("projects", projects)

            experience = ai_result.get("experience", experience)

        # -----------------------------
        # Convert AI JSON to strings
        # -----------------------------
        if isinstance(skills, dict):
            skills = json.dumps(skills)

        if isinstance(projects, list):
            projects = json.dumps(projects)

        if isinstance(experience, list):
            experience = json.dumps(experience)

            score = ai_result.get("score", 0)

            strengths = ai_result.get("strengths", "")

            suggestions = ai_result.get("suggestions", "")

        else:

            score = 0
            strengths = ""
            suggestions = ""

        # -----------------------------
        # Job Match Analysis
        # -----------------------------

        match_score = 0
        matched_skills = ""
        missing_skills = ""

        if job_description.strip():

            resume_text = f"""
Name:
{full_name}

Summary:
{summary}

Education:
{education}

Skills:
{skills}

Projects:
{projects}

Experience:
{experience}
"""

            job_match = analyze_job_match(
                resume_text,
                job_description
            )

            if job_match:

                match_score = job_match.get(
                    "match_score",
                    0
                )

                matched_skills = job_match.get(
                    "matched_skills",
                    ""
                )

                missing_skills = job_match.get(
                    "missing_skills",
                    ""
                )

        # -----------------------------
        # ATS Analysis
        # -----------------------------

        ats_score = 0
        ats_keywords = ""
        ats_missing_keywords = ""
        ats_suggestions = ""

        ats_result = analyze_ats(resume_text)

        if ats_result:

            ats_score = ats_result.get(
                "ats_score",
                0
            )

            ats_keywords = ats_result.get(
                "keywords",
                ""
            )

            ats_missing_keywords = ats_result.get(
                "missing_keywords",
                ""
            )

            ats_suggestions = ats_result.get(
                "suggestions",
                ""
            )

        # -----------------------------
        # Cover Letter
        # -----------------------------

        cover_letter = ""

        if job_description.strip():

            cover_letter = generate_cover_letter(
                resume_data,
                job_description
            )

            portfolio = generate_portfolio(
                resume_data
            )

        # -----------------------------
        # Save Resume
        # -----------------------------
        
        interview_questions = ""

        interview_answers = ""

        interview_result = generate_interview_questions(
            resume_data,
            job_description
        )

        if interview_result:
            interview_questions = interview_result.get(
        "questions",
        ""
        )

        interview_answers = interview_result.get(
        "answers",
        ""
       )


        resume = Resume(

            user_id=current_user.id,

            full_name=full_name,

            email=email,

            summary=summary,

            education=education,

            skills=skills,

            projects=projects,

            experience=experience,

            template=template,

            resume_score=score,

            resume_strengths=strengths,

            resume_suggestions=suggestions,

            profile_photo=profile_photo,

            job_description=job_description,

            match_score=match_score,

            matched_skills=matched_skills,

            missing_skills=missing_skills,

            ats_score=ats_score,

            ats_keywords=ats_keywords,

            ats_missing_keywords=ats_missing_keywords,

            ats_suggestions=ats_suggestions,

            cover_letter=cover_letter,

            interview_questions=interview_questions,

            interview_answers=interview_answers,

            portfolio_html=json.dumps(portfolio),

        )

        db.session.add(resume)

        db.session.commit()

        return redirect(
            url_for(
                "preview",
                id=resume.id
            )
        )

    return render_template(
        "create_resume.html"
    )


    return render_template(
        "create_resume.html"
    )

# ==========================
# Preview
# ==========================
@app.route("/preview/<int:id>")
@login_required
def preview(id):

    resume = Resume.query.get_or_404(id)
    resume.analytics_views += 1

    db.session.commit()

    if resume.user_id != current_user.id:
        return "Unauthorized"

    return render_template(
        "preview.html",
        resume=resume
    )

# ==========================
# Interview
# ==========================
@app.route("/interview/<int:id>")
@login_required
def interview(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:
        return "Unauthorized"

    # Convert Resume object into dictionary
    resume_data = {
        "name": resume.full_name,
        "summary": resume.summary,
        "education": resume.education,
        "skills": resume.skills,
        "projects": resume.projects,
        "experience": resume.experience
    }

    interview_data = generate_interview_questions(
        resume_data,
        resume.job_description or ""
    )

    return render_template(
        "interview.html",
        resume=resume,
        interview=interview_data
    )

# ==========================
# Chatbot
# ==========================
@app.route("/career_chat/<int:id>", methods=["GET", "POST"])
@login_required
def career_chat_page(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:
        return "Unauthorized"

    resume_data = {

        "name": resume.full_name,

        "summary": resume.summary,

        "education": resume.education,

        "skills": resume.skills,

        "projects": resume.projects,

        "experience": resume.experience

    }

    question = ""

    answer = ""

    if request.method == "POST":

        question = request.form["question"]

        answer = career_chat(
            resume_data,
            question
        )

    return render_template(
        "chatbot.html",
        resume=resume,
        question=question,
        answer=answer
    )


# ==========================
# Portfolio
# ==========================
@app.route("/portfolio/<int:id>")
@login_required
def portfolio(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:
        return "Unauthorized"

    import json

    portfolio = {}

    if resume.portfolio_html:

        try:

            portfolio = json.loads(resume.portfolio_html)

        except:

            portfolio = {}

    return render_template(

        "portfolio.html",

        resume=resume,

        portfolio=portfolio

    )

# ===========================
# Resume Analytics
# ===========================

@app.route("/analytics/<int:id>")
@login_required
def analytics(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:
        return "Unauthorized"

    completion = calculate_completion(resume)

    return render_template(
        "analytics.html",
        resume=resume,
        completion=completion
    )

# ==========================
# Download PDF
# ==========================

@app.route("/download_pdf/<int:id>")
@login_required
def download_pdf(id):

    resume = Resume.query.get_or_404(id)

    resume.downloads += 1

    db.session.commit()

    # Security check
    if resume.user_id != current_user.id:
        return "Unauthorized"

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    pdf_path = temp_file.name
    temp_file.close()

    generate_resume_pdf(
        resume,
        pdf_path
    )

    return send_file(
        pdf_path,
        as_attachment=True,
        download_name=f"{resume.full_name}_Resume.pdf"
    )

# ==========================
# Delete Resume
# ==========================


@app.route("/delete_resume/<int:id>")
@login_required
def delete_resume(id):


    resume = Resume.query.get_or_404(id)



    if resume.user_id != current_user.id:

        return "Unauthorized"



    db.session.delete(resume)

    db.session.commit()



    return redirect(

        url_for("dashboard")

    )





# ==========================
# Edit Resume
# ==========================

@app.route(
    "/edit_resume/<int:id>",
    methods=["GET", "POST"]
)
@login_required
def edit_resume(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:

        return "Unauthorized"

    if request.method == "POST":

     # -----------------------------
    # Save Current Resume Version
    # -----------------------------

        history = ResumeHistory(

        resume_id=resume.id,

        version=resume.version,

        summary=resume.summary,

        skills=resume.skills,

        projects=resume.projects,

        experience=resume.experience

    )

        db.session.add(history)

        resume.version += 1

        resume.full_name = request.form["name"]

        resume.email = request.form["email"]

        resume.summary = request.form["summary"]

        resume.education = request.form["education"]

        resume.skills = request.form["skills"]

        resume.projects = request.form["projects"]

        resume.experience = request.form["experience"]

        resume.template = request.form["template"]

        resume.job_description = request.form.get(
            "job_description",
            ""
        )

        # Upload New Profile Photo

        if "profile_photo" in request.files:

            file = request.files["profile_photo"]

            if file and file.filename != "":

                filename = secure_filename(file.filename)

                extension = os.path.splitext(filename)[1]

                unique_name = f"{uuid.uuid4()}{extension}"

                save_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    unique_name
                )

                file.save(save_path)

                resume.profile_photo = unique_name

        db.session.commit()

        return redirect(
            url_for(
                "preview",
                id=resume.id
            )
        )

    return render_template(
        "edit_resume.html",
        resume=resume
    )

# ==========================
# Resume History
# ==========================

@app.route("/history/<int:id>")
@login_required
def history(id):

    resume = Resume.query.get_or_404(id)

    if resume.user_id != current_user.id:
        return "Unauthorized"

    history = ResumeHistory.query.filter_by(
        resume_id=id
    ).order_by(
        ResumeHistory.version.desc()
    ).all()

    return render_template(
        "history.html",
        resume=resume,
        history=history
    )

# ==========================
# Restore Resume Version
# ==========================

@app.route("/restore/<int:history_id>")
@login_required
def restore_resume(history_id):

    history = ResumeHistory.query.get_or_404(
        history_id
    )

    resume = Resume.query.get_or_404(
        history.resume_id
    )

    if resume.user_id != current_user.id:

        return "Unauthorized"

    resume.summary = history.summary

    resume.skills = history.skills

    resume.projects = history.projects

    resume.experience = history.experience

    resume.version += 1

    db.session.commit()

    return redirect(

        url_for(

            "preview",

            id=resume.id

        )

    )

# ==========================
# Calculate
# ==========================


if __name__ == "__main__":

    app.run(
        debug=True
    )