from django.contrib import admin
from django.urls import path
from resume_app.views import upload_resume

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/upload/', upload_resume),  # ✅ better
]