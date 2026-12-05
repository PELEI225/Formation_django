
# Importation du module admin de Django
from django.contrib import admin

# Importation du modèle Products depuis models.py
from .models import Products


# Création d'une classe de personnalisation de l'administration Django
class AdminProduct(admin.ModelAdmin):

    # Définition des colonnes à afficher dans la liste des produits
    list_display = ('name', 'description', 'price', 'actif', 'image')


# Enregistrement du modèle Products dans l'interface d'administration
# AdminProduct permet d'appliquer notre personnalisation
admin.site.register(Products, AdminProduct)



