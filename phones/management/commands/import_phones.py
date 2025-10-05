import csv

from django.core.management.base import BaseCommand
from django.utils.text import slugify
from phones.models import Phone



class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('phones.csv', type=str)

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = csv.DictReader(file, delimiter=';')
            phones_to_create = []
            for item in phones:
                # TODO: Добавьте сохранение модели
                phone = Phone(
                    id=item['id'],
                    name=item['name'],
                    image=item['image'],
                    price=item['price'],
                    release_date=item['release_date'],
                    lte_exist=item['lte_exists'],
                    slug=slugify(item['name']))
                phones_to_create.append(phone)

            Phone.objects.bulk_create(phones_to_create, ignore_conflicts=True)







