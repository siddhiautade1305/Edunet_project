"""
URL configuration for smartcareer project.
"""
from django.contrib import admin
from django.urls import path
from roadmap import views

urlpatterns = [
    path('admin/', admin.site.urls),
     path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('generator/', views.generator, name='generator'),
    path('results/', views.results, name='results'),
    path('contact/', views.contact, name='contact'),
    path('api/generate-roadmap/', views.generate_roadmap, name='generate_roadmap'),
    path('api/available-careers/', views.get_available_careers, name='available_careers'),
   
]
