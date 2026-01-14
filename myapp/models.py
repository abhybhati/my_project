from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.CharField(max_length=10)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.title
