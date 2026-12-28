from django.urls import path
from . import views

urlpatterns = [
    path('home', views.home_page, name='home_page'),
    path('addbook/', views.addbooks_page, name='addbook_page'),
    path('search_book/', views.search_book, name='search_book'),
    path('addingBook/', views.addingBook, name='addingBook'),
    # path('listbook/', views.listbook, name='listbook'),
    path('deletebook/<int:id>/', views.deletebook, name='deletebook'),
    path('editbook/<int:id>/', views.editbook, name='editbook'),
    path('updatebook/', views.updatebook, name='updatebook'),

]