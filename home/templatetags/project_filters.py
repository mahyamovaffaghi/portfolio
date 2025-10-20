from django import template

register = template.Library()

@register.filter
def title_lang(main, lang):
    if lang == 'fa':
        return main.title_fa
    return main.title_en

@register.filter
def description_lang(main, lang):
    if lang == 'fa':
        return main.description_fa
    return main.description_en


@register.filter
def title_about_lang(about, lang):
    if lang == 'fa':
        return about.title_about_fa
    return about.title_about_en

@register.filter
def description_about_lang(about, lang):
    if lang == 'fa':
        return about.description_about_fa
    return about.description_about_en

@register.filter
def description_experience_lang(experience, lang):
    if lang == 'fa':
        return experience.description_job_fa
    return experience.description_job_en

@register.filter
def title_experience_lang(experience, lang):
    if lang == 'fa':
        return experience.title_job_fa
    return experience.title_job_en

@register.filter
def time_experience_lang(experience, lang):
    if lang == 'fa':
        return experience.time_job_fa
    return experience.time_job_en

@register.filter
def description_project_lang(project, lang):
    if lang == 'fa':
        return project.description_project_fa
    return project.description_project_en

@register.filter
def title_project_lang(project, lang):
    if lang == 'fa':
        return project.title_project_fa
    return project.title_project_en

@register.filter
def time_project_lang(project, lang):
    if lang == 'fa':
        return project.time_project_fa
    return project.time_project_en

@register.filter
def description_certificate_lang(certificate, lang):
    if lang == 'fa':
        return certificate.description_certificate_fa
    return certificate.description_certificate_en

@register.filter
def address_contact_lang(contact, lang):
    if lang == 'fa':
        return contact.address_fa
    return contact.address_en

@register.filter
def title_education_lang(education, lang):
    if lang == 'fa':
        return education.title_fa
    return education.title_en

@register.filter
def title_education_lang(education, lang):
    if lang == 'fa':
        return education.title_fa
    return education.title_en

@register.filter
def university_info_education_lang(education, lang):
    if lang == 'fa':
        return education.university_info_fa
    return education.university_info_en

@register.filter
def year_education_lang(education, lang):
    if lang == 'fa':
        return education.year_fa
    return education.year_en

