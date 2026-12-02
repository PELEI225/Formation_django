from django.db import models

class Products(models.Model):

    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models. DecimalField(max_digits=10000, decimal_places=2)


    class Meta:
        verbose_name = "Product"
        verbose_name_plural= "Products"

    def __str__(self):
        return self.name