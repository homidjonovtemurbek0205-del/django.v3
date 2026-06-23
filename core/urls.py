from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('sport/', views.sport_view, name='sport'),
    path('technology/', views.technology_view, name='technology'),
    path('politics/', views.politics_view, name='politics'),
]