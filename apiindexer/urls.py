from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('apiIndexer/', views.StandardView.as_view()),
]