from django.db import models

class Autor(models.Model):
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    national = models.CharField(max_length=50)
    date_of_birth = models.DateField() 

    def __str__(self):
        return f"{self.name} {self.last_name}"


class Libro(models.Model):
    title = models.CharField(max_length=200)
    publication_date = models.DateField()
    number_pages = models.PositiveIntegerField()
    author = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="libros")

    def __str__(self):
        return self.title


class Editorial(models.Model):
    publisher_name = models.CharField(max_length=150)
    address = models.CharField(max_length=200)
    country = models.CharField(max_length=50)
    books = models.ManyToManyField(Libro, related_name="editoriales")

    def __str__(self):
        return self.publisher_name