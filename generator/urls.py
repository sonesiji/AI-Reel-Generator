from django.urls import path
from . import views

app_name = 'generator'

urlpatterns = [
    path('', views.home, name='home'),
    path('gallery/', views.gallery, name='gallery'),
    path('api/create-reel/', views.create_reel, name='create_reel'),
    path('api/story/<int:story_id>/status/', views.get_story_status, name='story_status'),
    path('api/reels/', views.list_reels, name='list_reels'),
    path('reel/<int:story_id>/', views.view_reel, name='view_reel'),
    path('processing/<int:story_id>/', views.processing, name='processing'),
    path('result/<int:story_id>/', views.result, name='result'),
]
