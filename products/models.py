
# Importation du module models de Django
from django.db import models


# Création du modèle Products (table dans la base de données)
class Products(models.Model):

    # Champ permettant d'enregistrer le nom du produit (150 caractères maximum)
    name = models.CharField(max_length=150)

    # Champ permettant d'enregistrer une description longue du produit
    description = models.TextField()

    # Champ permettant d'enregistrer le prix du produit
    # max_digits : nombre total de chiffres
    # decimal_places : nombre de chiffres après la virgule
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # Champ permettant d'ajouter une image au produit
    # upload_to : dossier où les images seront stockées
    # null=True : autorise une valeur NULL dans la base de données
    # blank=True : autorise le champ à rester vide dans les formulaires
    image = models.ImageField(upload_to='images/', null=True, blank=True)

    # Champ booléen indiquant si le produit est actif
    # True par défaut : le produit est actif
    actif = models.BooleanField(default=True)


    # Classe Meta : permet de configurer le comportement du modèle
    class Meta:

        # Nom affiché au singulier dans l'administration Django
        verbose_name = "Product"

        # Nom affiché au pluriel dans l'administration Django
        verbose_name_plural = "Products"


    # Méthode spéciale permettant d'afficher le nom du produit
    # au lieu de Products object (1), Products object (2), etc.
    def __str__(self):

        # Retourne le nom du produit
        return self.name
