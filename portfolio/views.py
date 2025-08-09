from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator
from .models import Project

# Create your views here.

def home(request):
    """Vue de la page d'accueil avec les projets en vedette"""
    featured_projects = Project.objects.filter(is_featured=True).order_by('order', '-date_created')[:6]
    recent_projects = Project.objects.all().order_by('-date_created')[:6]
    
    context = {
        'featured_projects': featured_projects,
        'recent_projects': recent_projects,
    }
    return render(request, 'portfolio/home.html', context)

class ProjectListView(ListView):
    """Vue pour afficher tous les projets"""
    model = Project
    template_name = 'portfolio/projects.html'
    context_object_name = 'projects'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = Project.objects.all().order_by('order', '-date_created')
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Project.CATEGORY_CHOICES
        context['current_category'] = self.request.GET.get('category', '')
        return context

class ProjectDetailView(DetailView):
    """Vue pour afficher les détails d'un projet"""
    model = Project
    template_name = 'portfolio/project_detail.html'
    context_object_name = 'project'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Projets similaires (même catégorie)
        context['related_projects'] = Project.objects.filter(
            category=self.object.category
        ).exclude(pk=self.object.pk).order_by('-date_created')[:3]
        return context

def about(request):
    """Vue pour la page À propos"""
    return render(request, 'portfolio/about.html')

def services(request):
    """Vue pour la page Services"""
    return render(request, 'portfolio/services.html')

def contact(request):
    """Vue pour la page Contact"""
    return render(request, 'portfolio/contact.html')

def booking(request):
    """Vue pour la page Booking"""
    return render(request, 'portfolio/booking.html')

def team(request):
    """Vue pour la page Team"""
    return render(request, 'portfolio/team.html')

def testimonials(request):
    """Vue pour la page Testimonials"""
    return render(request, 'portfolio/testimonials.html')
