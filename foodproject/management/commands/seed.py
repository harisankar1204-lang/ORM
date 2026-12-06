from django.core.management.base import BaseCommand
from delivery.models import Restaurant, MenuItem


class Command(BaseCommand):
    help = 'Load sample restaurants and menu items'

    def handle(self, *args, **kwargs):
        data = {
            ('Saravana Bhavan', 'South Indian', 'T Nagar, Chennai', 4.5): [
                ('Masala Dosa', 90, True), ('Idli (2 pcs)', 50, True), ('Filter Coffee', 30, True)],
            ('Anjappar', 'Chettinad', 'Anna Nagar, Chennai', 4.3): [
                ('Chicken Biryani', 250, False), ('Chicken 65', 180, False), ('Veg Meals', 150, True)],
            ('Pizza Corner', 'Italian', 'Velachery, Chennai', 4.0): [
                ('Margherita Pizza', 220, True), ('Pepperoni Pizza', 320, False), ('Garlic Bread', 110, True)],
        }
        for (name, cuisine, addr, rating), items in data.items():
            r, _ = Restaurant.objects.get_or_create(name=name, defaults=dict(cuisine=cuisine, address=addr, rating=rating))
            for n, p, v in items:
                MenuItem.objects.get_or_create(restaurant=r, name=n, defaults=dict(price=p, is_veg=v))
        self.stdout.write(self.style.SUCCESS('Sample data loaded'))
