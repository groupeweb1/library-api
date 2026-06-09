from django.db import models

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    date_publication = models.DateField()
    isbn = models.CharField(max_length=20)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre