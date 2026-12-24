from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home_page'),
    path('addbook/', views.addbooks_page, name='addbook_page'),
    path('addingBook/', views.addingBook, name='addingBook'),
    path('listbook/', views.listbook, name='listbook'),
    path('deletebook/', views.deletebook, name='deletebook'),
    path('editbook/', views.editbook, name='editbook'),
    path('updatebook/', views.updatebook, name='updatebook'),

]