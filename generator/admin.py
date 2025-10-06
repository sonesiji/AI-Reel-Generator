from django.contrib import admin
from .models import Story, Scene, Reel


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ['theme', 'title', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['theme', 'title', 'content']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Scene)
class SceneAdmin(admin.ModelAdmin):
    list_display = ['story', 'scene_number', 'description', 'duration']
    list_filter = ['story']
    search_fields = ['description', 'visual_prompt']


@admin.register(Reel)
class ReelAdmin(admin.ModelAdmin):
    list_display = ['story', 'status', 'duration', 'created_at']
    list_filter = ['status', 'created_at']
    readonly_fields = ['created_at']
