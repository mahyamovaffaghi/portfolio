from django.db import models
from django.forms import ModelForm


class MainPage(models.Model):
    title_fa = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255)
    description_fa = models.TextField()
    description_en = models.TextField()

    def __str__(self):
        return self.title_en


class About(models.Model):
    image_about = models.ImageField(upload_to='about_images/')
    title_about_fa = models.CharField(max_length=255)
    title_about_en = models.CharField(max_length=255)
    description_about_fa = models.TextField()
    description_about_en = models.TextField()

    def __str__(self):
        return self.title_about_en


class JobExperience(models.Model):
    title_job_fa = models.CharField(max_length=255)
    title_job_en = models.CharField(max_length=255)
    time_job_fa = models.CharField(max_length=255)
    time_job_en = models.CharField(max_length=255)
    description_job_fa = models.TextField()
    description_job_en = models.TextField()

    def __str__(self):
        return self.title_job_en


class Skill(models.Model):
    title_skill_en = models.CharField(max_length=255)

    def __str__(self):
        return self.title_skill_en


class Project(models.Model):
    image_project = models.ImageField(upload_to='project_images/', null=True, blank=True)
    title_project_fa = models.CharField(max_length=255)
    title_project_en = models.CharField(max_length=255)
    time_project_fa = models.CharField(max_length=255)
    time_project_en = models.CharField(max_length=255)
    description_project_fa = models.TextField()
    description_project_en = models.TextField()
    url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title_project_en


class Certificates(models.Model):
    image_certificate = models.ImageField(upload_to='certificate_images/', null=True, blank=True)
    description_certificate_fa = models.CharField(max_length=200)
    description_certificate_en = models.CharField(max_length=200)

class ContactInfo(models.Model):
    phone_number = models.CharField(max_length=12)
    email = models.EmailField()
    address_en = models.TextField()
    address_fa = models.TextField()

    def __str__(self):
        return self.phone_number

class ContactMe(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=500)
    message = models.TextField()

    def __str__(self):
        return f'{self.name} || {self.subject}'


class Education(models.Model):
    title_fa = models.CharField(max_length=700)
    university_info_fa = models.CharField(max_length=700)
    year_fa = models.CharField(max_length=50)
    title_en = models.CharField(max_length=700)
    university_info_en = models.CharField(max_length=700)
    year_en = models.CharField(max_length=50)

    def __str__(self):
        return self.title_en

class ContactMeForm(ModelForm):
    class Meta:
        model = ContactMe
        fields = '__all__'
