from django.db import models
from django.utils import timezone
import json


class Story(models.Model):
    """Represents a generated story based on a theme"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('generating', 'Generating'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    theme = models.CharField(max_length=500, help_text="The theme/topic for the story")
    title = models.CharField(max_length=200, blank=True)
    content = models.TextField(blank=True, help_text="Full story content")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    error_message = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Stories'
    
    def __str__(self):
        return f"{self.theme} - {self.status}"


class Scene(models.Model):
    """Represents a single scene within a story"""
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='scenes')
    scene_number = models.IntegerField()
    description = models.TextField(help_text="Scene description/narration")
    visual_prompt = models.TextField(help_text="Prompt for image generation")
    image_url = models.URLField(blank=True, null=True)
    image_path = models.CharField(max_length=500, blank=True)
    duration = models.FloatField(default=3.0, help_text="Duration in seconds")
    
    class Meta:
        ordering = ['scene_number']
        unique_together = ['story', 'scene_number']
    
    def __str__(self):
        return f"Scene {self.scene_number} - {self.story.theme}"


class Reel(models.Model):
    """Represents a compiled video reel"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    story = models.OneToOneField(Story, on_delete=models.CASCADE, related_name='reel')
    video_path = models.CharField(max_length=500, blank=True)
    thumbnail_path = models.CharField(max_length=500, blank=True)
    duration = models.FloatField(default=0.0, help_text="Total duration in seconds")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    error_message = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Reel for: {self.story.theme}"
