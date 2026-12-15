from django.urls import path

from . import views

app_name = 'blog'
urlpatterns = [
    path('reviews/', views.reviews, name='reviews'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('posts/<slug:slug>/', views.post, name='post'),
]

