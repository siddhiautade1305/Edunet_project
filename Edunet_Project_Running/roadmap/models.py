from django.db import models


class RoadmapRequest(models.Model):
    """Model to store roadmap generation requests"""
    name = models.CharField(max_length=200)
    current_role = models.CharField(max_length=200)
    target_role = models.CharField(max_length=200)
    experience_years = models.IntegerField()
    skills = models.TextField()
    goals = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.current_role} to {self.target_role}"
