from django.db import models

class Author(models.Model):
    name = models.CharField(verbose_name="автор")

    def __str__(self):
        return self.name    

class Publishing(models.Model):
    name = models.CharField(verbose_name="Издательство")

    def __str__(self):
        return self.name

class Book(models.Model):
    name = models.CharField(verbose_name="Книга")
    authors = models.ForeignKey(Author, on_delete=models.CASCADE)
    publishings = models.ForeignKey(Publishing, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name