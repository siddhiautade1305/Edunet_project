from django.contrib import admin
from .models import RoadmapRequest


@admin.register(RoadmapRequest)
class RoadmapRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'current_role', 'target_role', 'experience_years', 'created_at']
    list_filter = ['created_at', 'current_role', 'target_role']
    search_fields = ['name', 'current_role', 'target_role']
