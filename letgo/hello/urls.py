from django.urls import path, include
from .views import publish

urlpatterns = [
    path('', publish)
]