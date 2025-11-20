from django.shortcuts import render
from django.db.models import Sum, F, Count
from .models import Author, Publishing, Book


def publish(request):
    publishings_count = Publishing.objects.annotate(
        book_count=Count('book')
    ).order_by('-book_count')

    context = {
            'publishings_count': publishings_count
    }
    return render (request, 'publ.html', context)
    