from django.db import models


class Resume(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15, blank=True)

    resume = models.FileField(upload_to="resumes/")

    job_description = models.TextField()

    ats_score = models.IntegerField(default=0)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    