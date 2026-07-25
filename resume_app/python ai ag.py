import pdfplumber

from rest_framework import viewsets

from .models import Resume
from .serializers import ResumeSerializer


class ResumeViewSet(viewsets.ModelViewSet):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer

    def perform_create(self, serializer):
        resume = serializer.save()

        extracted_text = ""

        with pdfplumber.open(resume.resume_file.path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"

        resume.extracted_text = extracted_text
        resume.save()

        print("========== RESUME TEXT ==========")
        print(extracted_text)
        print("=================================")

