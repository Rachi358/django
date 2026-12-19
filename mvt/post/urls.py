from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.blog_list, name='blog_list'),
]