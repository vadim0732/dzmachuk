from django.shortcuts import render
from django.db.models import Sum, F, Count
from .models import Author, Publishing, Book



publishings_count = Publishing.objects.annotate(
    book_count=Count('book')
)cd