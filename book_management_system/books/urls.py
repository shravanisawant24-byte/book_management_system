from django.urls import path
from . import views, api_views

urlpatterns = [
    # Web HTML Routes
    path('', views.book_list, name='book_list'),
    path('add/', views.book_create, name='book_create'),
    path('edit/<int:pk>/', views.book_update, name='book_update'),
    path('delete/<int:pk>/', views.book_delete, name='book_delete'),

    # REST API JSON Routes
    path('api/books/', api_views.BookListCreateAPI.as_view(), name='api_book_list'),
    path('api/books/<int:pk>/', api_views.BookDetailAPI.as_view(), name='api_book_detail'),
]