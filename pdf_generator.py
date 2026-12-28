from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)
from reportlab.lib.colors import HexColor


def generate_resume_pdf(resume, filepath):

    pdf = SimpleDocTemplate(
        filepath,
        pagesize=letter,
        rightMargin=35,
        leftMargin=35,
        topMargin=35,
        bottomMargin=35
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    title_style.textColor = HexColor("#1f4e79")

    heading_style = styles["Heading2"]
    heading_style.textColor = HexColor("#1f4e79")

    normal_style = styles["BodyText"]

    content = []

    # =====================================================
    # HEADER
    # =====================================================

    content.append(
        Paragraph(
            f"<b>{resume.full_name}</b>",
            title_style
        )
    )

    content.append(
        Paragraph(
            resume.email,
            normal_style
        )
    )

    content.append(
        Paragraph(
            f"Template : {resume.template.title()}",
            normal_style
        )
    )

    content.append(Spacer(1, 10))
    content.append(HRFlowable(width="100%"))
    content.append(Spacer(1, 15))

    # =====================================================
    # RESUME SECTIONS
    # =====================================================

    sections = [

        ("Professional Summary", resume.summary),

        ("Education", resume.education),

        ("Skills", resume.skills),

        ("Projects", resume.projects),

        ("Experience", resume.experience)

    ]

    for title, text in sections:

        if text:

            content.append(
                Paragraph(
                    title,
                    heading_style
                )
            )

            content.append(
                Paragraph(
                    text.replace("\n", "<br/>"),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 12)
            )

    # =====================================================
    # AI RESUME ANALYSIS
    # =====================================================

    content.append(HRFlowable(width="100%"))
    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "AI Resume Analysis",
            heading_style
        )
    )

    if resume.resume_score is not None:

        content.append(
            Paragraph(
                f"<b>Resume Score:</b> {resume.resume_score}/100",
                normal_style
            )
        )

        content.append(Spacer(1, 8))

    if resume.resume_strengths:

        content.append(
            Paragraph(
                "<b>Strengths</b>",
                normal_style
            )
        )

        content.append(
            Paragraph(
                resume.resume_strengths.replace(
                    "\n",
                    "<br/>"
                ),
                normal_style
            )
        )

        content.append(
            Spacer(1, 10)
        )

    if resume.resume_suggestions:

        content.append(
            Paragraph(
                "<b>Suggestions</b>",
                normal_style
            )
        )

        content.append(
            Paragraph(
                resume.resume_suggestions.replace(
                    "\n",
                    "<br/>"
                ),
                normal_style
            )
        )

        content.append(
            Spacer(1, 15)
        )

    # =====================================================
    # JOB MATCH REPORT
    # =====================================================

    if resume.job_description:

        content.append(HRFlowable(width="100%"))
        content.append(Spacer(1, 12))

        content.append(
            Paragraph(
                "AI Job Match Report",
                heading_style
            )
        )

        content.append(
            Paragraph(
                f"<b>Match Score:</b> {resume.match_score}/100",
                normal_style
            )
        )

        content.append(
            Spacer(1, 8)
        )

        if resume.matched_skills:

            content.append(
                Paragraph(
                    "<b>Matched Skills</b>",
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    resume.matched_skills.replace(
                        "\n",
                        "<br/>"
                    ),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 8)
            )

        if resume.missing_skills:

            content.append(
                Paragraph(
                    "<b>Missing Skills</b>",
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    resume.missing_skills.replace(
                        "\n",
                        "<br/>"
                    ),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 15)
            )

    # =====================================================
    # ATS ANALYSIS
    # =====================================================

    if hasattr(resume, "ats_score"):

        content.append(HRFlowable(width="100%"))
        content.append(Spacer(1, 12))

        content.append(
            Paragraph(
                "ATS Compatibility Report",
                heading_style
            )
        )

        content.append(
            Paragraph(
                f"<b>ATS Score:</b> {resume.ats_score}/100",
                normal_style
            )
        )

        content.append(
            Spacer(1, 8)
        )

        if getattr(resume, "ats_keywords", None):

            content.append(
                Paragraph(
                    "<b>Detected Keywords</b>",
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    resume.ats_keywords.replace(
                        "\n",
                        "<br/>"
                    ),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 8)
            )

        if getattr(resume, "ats_missing_keywords", None):

            content.append(
                Paragraph(
                    "<b>Missing Keywords</b>",
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    resume.ats_missing_keywords.replace(
                        "\n",
                        "<br/>"
                    ),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 8)
            )

        if getattr(resume, "ats_suggestions", None):

            content.append(
                Paragraph(
                    "<b>ATS Suggestions</b>",
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    resume.ats_suggestions.replace(
                        "\n",
                        "<br/>"
                    ),
                    normal_style
                )
            )

            content.append(
                Spacer(1, 10)
            )

    # =====================================================
    # FOOTER
    # =====================================================

    content.append(HRFlowable(width="100%"))
    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "<font size=9 color='grey'>Generated using AI Resume Builder</font>",
            normal_style
        )
    )

    pdf.build(content)