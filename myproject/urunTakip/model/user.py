from django.db import models

class Kullanici(models.Model):
    ad = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.ad