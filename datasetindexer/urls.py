from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('datasetIndexer/', views.StandardView.as_view()),
]