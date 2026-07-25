from django import forms
from .models import Resume


class ResumeForm(forms.ModelForm):

    class Meta:
        model = Resume

        fields = [
            "name",
            "email",
            "resume",
            "job_description",
        ]

        widgets = {

            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your full name"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your email"
            }),

            "resume": forms.FileInput(attrs={
                "class": "form-control"
            }),

            "job_description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 8,
                "placeholder": "Paste the Job Description here..."
            }),

        }