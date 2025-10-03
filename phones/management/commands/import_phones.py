import os
import csv
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from phones.models import Phone


class Command(BaseCommand):
    help = 'Import phones from csv'

    def handle(self, *args, **kwargs):
        csv_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
            'phones.csv'
        )
        self.stdout.write(f'Загружаем данные из: {csv_path}')

        with open(csv_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=';')
            for row in reader:
                slug_value = slugify(row['name'])  # <-- генерируем slug из name
                Phone.objects.update_or_create(
                    slug=slug_value,
                    defaults={
                        'name': row['name'],
                        'price': row['price'],
                        'image': row['image'],
                        'release_date': row['release_date'],
                        'lte_exists': row['lte_exists'].lower() in ('true', '1'),
                    }
                )
        self.stdout.write(self.style.SUCCESS('✅ Phones imported successfully!'))
