from django.urls import path
from .views import BookListAPIview, BookDetailAPIview

urlpatterns = [
    path('books/', BookListAPIview.as_view()),
    path('books/<int:pk>', BookDetailAPIview.as_view()),
]