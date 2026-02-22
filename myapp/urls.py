from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('joke/', views.joke, name='joke'),
    path('password/', views.generate_password, name='password'),
    path('citat/', views.generate_citat, name='citat'),
    path('movie/', views.generate_movies, name='movie'),
    path('randomlist/', views.list, name='list'),
    path('magic/', views.magic_page, name='magic_page'),
    path('cube/', views.generate_cube, name='generate_cube'),
    path('coin/', views.generate_coin, name='generate_coin'),

]