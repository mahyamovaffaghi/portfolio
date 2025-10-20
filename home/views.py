from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from django.core.mail import send_mail


def main(request):
    lang = request.session.get('lang', 'en')
    main_content = MainPage.objects.order_by('-id').first()  # آیتم آخر بر اساس i
    return render(request, 'home/home.html', {
        'main_content': main_content,
        'language': lang,
    })


def about(request):
    lang = request.session.get('lang', 'en')
    about_content = About.objects.order_by('-id').first()
    skills = Skill.objects.all()
    return render(request, 'home/about.html', {
        'about_content': about_content,
        'language': lang,
        'skills': skills
    })


def experience(request):
    lang = request.session.get('lang', 'en')
    experience_content = JobExperience.objects.order_by('-id')
    return render(request, 'home/experience.html', {
        'experience_content': experience_content,
        'language': lang,
    })


def project(request):
    lang = request.session.get('lang', 'en')
    project_content = Project.objects.all()
    return render(request, 'home/project.html', {
        'project_content': project_content,
        'language': lang,
    })


def education(request):
    lang = request.session.get('lang', 'en')
    education_content = Education.objects.all()
    certificates = Certificates.objects.all()
    return render(request, 'home/education.html', {'certificates': certificates, 'language': lang, 'education_content' : education_content})


def contact_me(request):
    lang = request.session.get('lang', 'en')
    form_contact = ContactMeForm()
    contactInfo = ContactInfo.objects.order_by('-id').first()
    return render(request, 'home/contact.html',
                  {'contactInfo': contactInfo, 'language': lang, 'form_contact': form_contact})


def send_message(request):
    url = request.META.get('HTTP_REFERER')
    if request.method == 'POST':
        form_contact = ContactMeForm(request.POST)
        if form_contact.is_valid():
            contact = form_contact.save()


            subject = f"پیام جدید از سایت: {contact.subject}"
            message = f"""
            نام: {contact.name}
            ایمیل: {contact.email}
            موضوع: {contact.subject}
            پیام:
            {contact.message}
            """

            send_mail(
                subject,
                message,
                'movaffaghimahya2005@gmail.com',
                ['movaffaghimahya2005@gmail.com'],
            )

            messages.success(request, "پیام شما با موفقیت ارسال شد ✅")
    return redirect(url)


def switch_language(request):
    current = request.session.get('lang', 'en')
    request.session['lang'] = 'fa' if current == 'en' else 'en'
    return_url = request.META.get('HTTP_REFERER', '/')
    return redirect(return_url)
