from django.db import models

# Create your models here.

class Pokemon(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    height = models.IntegerField()
    weight = models.IntegerField()
    image_url = models.URLField(max_length=200)
    types = models.CharField(max_length=100)

    def __str__(self):
        return self.name