from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'client', 'is_featured', 'date_created', 'order')
    list_filter = ('category', 'is_featured', 'date_created')
    search_fields = ('title', 'description', 'client')
    list_editable = ('is_featured', 'order')
    ordering = ('order', '-date_created')
    readonly_fields = ('date_created',)
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'description', 'category', 'client')
        }),
        ('Image et affichage', {
            'fields': ('image', 'is_featured', 'order')
        }),
        ('Métadonnées', {
            'fields': ('date_created',),
            'classes': ('collapse',)
        }),
    )
