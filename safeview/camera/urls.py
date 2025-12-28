from django.urls import path
from . import views

urlpatterns = [
    path('live/', views.live_feed, name='live_feed'),
]
