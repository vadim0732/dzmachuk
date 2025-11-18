from django.contrib import admin
from .models import Author, Publishing, Book

admin.site.register(Author)
admin.site.register(Publishing)
admin.site.register(Book)