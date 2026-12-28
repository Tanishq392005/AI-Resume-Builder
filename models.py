from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()


class User(db.Model, UserMixin):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(100),
        unique=True
    )

    password = db.Column(
        db.String(200)
    )


    resumes = db.relationship(
        "Resume",
        backref="user",
        lazy=True
    )

class Resume(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )

    full_name = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(100)
    )

    summary = db.Column(
        db.Text
    )

    education = db.Column(
        db.Text
    )

    skills = db.Column(
        db.Text
    )

    projects = db.Column(
        db.Text
    )

    experience = db.Column(
        db.Text
    )

    # Resume Template

    template = db.Column(
        db.String(50),
        default="modern"
    )

    portfolio_html = db.Column(db.Text)

    # ==========================
    # AI Resume Analysis
    # ==========================

    resume_score = db.Column(
        db.Integer,
        nullable=True
    )

    resume_strengths = db.Column(
        db.Text,
        nullable=True
    )

    resume_suggestions = db.Column(
        db.Text,
        nullable=True
    )

    # ==========================
    # Profile Photo
    # ==========================

    profile_photo = db.Column(
        db.String(255),
        nullable=True
    )

    # ==========================
    # Job Description
    # ==========================

    job_description = db.Column(
        db.Text,
        nullable=True
    )

    match_score = db.Column(
        db.Integer,
        nullable=True
    )

    matched_skills = db.Column(
        db.Text,
        nullable=True
    )

    missing_skills = db.Column(
        db.Text,
        nullable=True
    )

    # ==========================
    # ATS Analysis
    # ==========================


    ats_score = db.Column(
        db.Integer,
        nullable=True
    )


    ats_keywords = db.Column(
        db.Text, 
        nullable=True
    )


    ats_missing_keywords = db.Column(
        db.Text,
        nullable=True
    )


    ats_suggestions = db.Column(
        db.Text,
        nullable=True
    )
    
    cover_letter = db.Column(
    db.Text,
    nullable=True
    )
    # ==========================
    # AI Interview Preparation
    # ==========================

    interview_questions = db.Column(
        db.Text,
        nullable=True
    )

    interview_answers = db.Column(
        db.Text,
        nullable=True
    )

    interview_score = db.Column(
        db.Integer,
        nullable=True
    )

    interview_feedback = db.Column(
        db.Text,
        nullable=True
    )
    portfolio_html = db.Column(
        db.Text,
        nullable=True
    )
    analytics_views = db.Column(
        db.Integer, 
        default=0
    )

    downloads = db.Column(
        db.Integer, 
        default=0
    )

    last_updated = db.Column(
        db.DateTime, 
        default=datetime.utcnow
    )

    created_on = db.Column(
        db.DateTime, 
        default=datetime.utcnow
    )

class ResumeHistory(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    resume_id = db.Column(
        db.Integer,
        db.ForeignKey("resume.id")
    )

    version = db.Column(db.Integer)

    summary = db.Column(db.Text)

    skills = db.Column(db.Text)

    projects = db.Column(db.Text)

    experience = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

