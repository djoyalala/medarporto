from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.home, name='home'),
    path('projects/', views.ProjectListView.as_view(), name='projects'),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    
    # Pages principales
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    
    # Pages du dropdown
    path('booking/', views.booking, name='booking'),
    path('team/', views.team, name='team'),
    path('testimonials/', views.testimonials, name='testimonials'),
]
