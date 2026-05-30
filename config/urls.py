from django.contrib import admin
from django.urls import path

from books.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', book_list, name='book_list'),
    path('<int:pk>/', book_detail, name='book_detail'),
    path('create/', book_create, name='book_create'),
    path('<int:pk>/edit/', book_update, name='book_update'),
    path('<int:pk>/delete/', book_delete, name='book_delete')
]
