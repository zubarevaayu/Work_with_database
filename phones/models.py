from django.db import models
import csv

from main.settings import PHONES_CSV

class Phone(models.Model):
    # TODO: Добавьте требуемые поля
    name = models.CharField(max_length=100, null=False)
    image = models.URLField(default=None)
    price = models.IntegerField(default=None)
    release_date = models.DateField()
    lte_exist = models.BooleanField()
    slug = models.SlugField(max_length=100)

    def __str__(self):
        return f'{self.id}: {self.name}'

