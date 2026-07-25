from django.shortcuts import render, redirect
from .forms import ResumeForm

from .utils import (
    extract_text,
    extract_skills,
    match_skills,
    calculate_ats_score,
    generate_recommendations,
)


def home(request):
    return redirect("upload")


def upload_resume(request):

    if request.method == "POST":

        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():

            resume = form.save()

            # Extract resume text
            resume_text = extract_text(resume.resume.path)

            # Job Description
            job_description = resume.job_description

            # Skills
            resume_skills = extract_skills(resume_text)

            matched_skills, missing_skills = match_skills(
                resume_text,
                job_description
            )

            jd_skills = extract_skills(job_description)

            ats_score = calculate_ats_score(
                matched_skills,
                jd_skills
            )

            recommendations = generate_recommendations(
                missing_skills
            )

            # Save ATS score in database
            resume.ats_score = ats_score
            resume.save()

            return render(request, "result.html", {

                "resume": resume,

                "resume_text": resume_text,

                "resume_skills": resume_skills,

                "matched_skills": matched_skills,

                "missing_skills": missing_skills,

                "ats_score": ats_score,

                "recommendations": recommendations,

            })

    else:

        form = ResumeForm()

    return render(request, "upload.html", {"form": form})