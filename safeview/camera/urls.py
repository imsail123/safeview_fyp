from django.urls import path
from . import views

urlpatterns = [
    path("",views.dashboard,name='dashboard'),
    path('live/', views.live_feed, name='live_feed'),
    path("view/", views.live_page, name="live_page"),
    path("stop/", views.stop_camera, name="stop_camera"),

]
