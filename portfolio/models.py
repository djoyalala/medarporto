from django.db import models
from django.utils import timezone

# Create your models here.

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Design'),
        ('graphic', 'Graphic Design'),
        ('ui', 'UI/UX Design'),
        ('branding', 'Branding'),
        ('illustration', 'Illustration'),
        ('other', 'Autre'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    image = models.ImageField(upload_to='projects/', verbose_name="Image")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Catégorie")
    client = models.CharField(max_length=100, blank=True, verbose_name="Client")
    date_created = models.DateTimeField(default=timezone.now, verbose_name="Date de création")
    is_featured = models.BooleanField(default=False, verbose_name="Projet en vedette")
    order = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    
    class Meta:
        ordering = ['order', '-date_created']
        verbose_name = "Projet"
        verbose_name_plural = "Projets"
    
    def __str__(self):
        return self.title
