### Basic Django Project Code: Vision 10+2 Competitive Exam App

# Step 1: Create a Django project (run this in terminal)
# django-admin startproject vision10plus2

# Step 2: Create an app inside the project
# cd vision10plus2
# python manage.py startapp exams

# Step 3: Add 'exams' to INSTALLED_APPS in settings.py

# settings.py (inside vision10plus2/settings.py)
INSTALLED_APPS = [
    ...
    'exams',
]

# Step 4: Create models for Exam and Category
# exams/models.py
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Exam(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    eligibility = models.TextField()
    exam_date = models.DateField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    official_link = models.URLField()

    def __str__(self):
        return self.title

# Step 5: Register models in admin panel
# exams/admin.py
from django.contrib import admin
from .models import Exam, Category

admin.site.register(Exam)
admin.site.register(Category)

# Step 6: Create views to display exam data
# exams/views.py
from django.shortcuts import render
from .models import Exam

def home(request):
    exams = Exam.objects.all()
    return render(request, 'home.html', {'exams': exams})

# Step 7: Set up URLs
# vision10plus2/urls.py
from django.contrib import admin
from django.urls import path
from exams import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
]

# Step 8: Create a basic HTML template
# templates/home.html
<!DOCTYPE html>
<html>
<head>
    <title>Vision 10+2 Competitive Exams</title>
</head>
<body>
    <h1>All India Competitive Exams</h1>
    <ul>
        {% for exam in exams %}
            <li>
                <strong>{{ exam.title }}</strong><br>
                Eligibility: {{ exam.eligibility }}<br>
                Date: {{ exam.exam_date }}<br>
                <a href="{{ exam.official_link }}">Official Link</a>
            </li>
        {% endfor %}
    </ul>
</body>
</html>

# Step 9: Run migrations and start server
# python manage.py makemigrations
# python manage.py migrate
# python manage.py runserver
