from django.db import models

class Products(models.Model):

    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models. DecimalField(max_digits=10000, decimal_places=2)
