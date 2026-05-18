from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('notebookIndexer/', views.StandardView.as_view()),
]