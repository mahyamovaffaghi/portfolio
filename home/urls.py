from django.urls import path
from . import views
app_name = 'home'

urlpatterns = [
    path('', views.main, name='main'),
    path('about/', views.about, name='about'),
    path('experience/', views.experience, name='experience'),
    path('project/', views.project, name='project'),
    path('education/', views.education, name='education'),
    path('contact-me/', views.contact_me, name='contact_me'),
    path('send_message/', views.send_message, name='send_message'),
    path('switch-lang/', views.switch_language, name='switch_language'),
]