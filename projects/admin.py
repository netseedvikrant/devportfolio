from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'featured')
    list_filter = ('featured', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)
