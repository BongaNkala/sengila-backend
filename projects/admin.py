from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_code', 'school_name', 'contractor', 'status', 'budget']
    list_filter = ['status', 'health_status']
    search_fields = ['project_code', 'school_name']
