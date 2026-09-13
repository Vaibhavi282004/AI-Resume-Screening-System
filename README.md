# AI Resume Screening System

An AI-based resume screening web application built with Django. The system analyzes uploaded resumes and compares them with job requirements to generate a relevance score and help simplify the initial candidate screening process.

## Features

- Upload resumes for screening
- Extract text from PDF resumes
- Analyze resume content
- Match resume skills with job requirements
- Generate a resume relevance/ATS-style score
- Identify matching skills
- Simple and user-friendly web interface
- Django-based backend

## Technologies Used

- Python
- Django
- Machine Learning
- Natural Language Processing (NLP)
- TF-IDF
- Cosine Similarity
- Regular Expressions (Regex)
- scikit-learn
- PDF Text Extraction
- HTML
- CSS

  

## How It Works

1. The user uploads a resume in PDF format.
2. The system extracts the text from the resume.
3. Relevant skills and information are identified from the extracted text.
4. Resume content is compared with the required job skills.
5. TF-IDF and Cosine Similarity are used to calculate the similarity between the resume and job requirements.
6. The system generates a relevance score to assist with resume screening.

## Project Structure

```text
AI-Resume-Screening-System/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── resume_app/
│   ├── views.py
│   ├── models.py
│   ├── urls.py
│   └── ...
│
├── manage.py
├── .gitignore
└── README.md
