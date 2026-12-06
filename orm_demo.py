# Run with: python manage.py shell < orm_demo.py
from django.db.models import Count, Sum, Avg, F, Q
from delivery.models import *

print("1. All restaurants:", list(Restaurant.objects.all()))
print("2. Rating >= 4.3:", list(Restaurant.objects.filter(rating__gte=4.3)))
print("3. Veg items under Rs.200:", list(MenuItem.objects.filter(is_veg=True, price__lt=200)))
print("4. Chettinad or Italian:", list(Restaurant.objects.filter(Q(cuisine='Chettinad') | Q(cuisine='Italian'))))
print("5. Menu count per restaurant:", list(Restaurant.objects.annotate(n=Count('menu_items')).values_list('name', 'n')))
print("6. Average menu price:", MenuItem.objects.aggregate(avg=Avg('price')))
print("7. Costliest items first:", list(MenuItem.objects.order_by('-price')[:3]))
print("8. Revenue (all order items):", OrderItem.objects.aggregate(total=Sum(F('menu_item__price') * F('quantity'))))
print("9. Orders by status:", list(Order.objects.values('status').annotate(c=Count('id'))))
print("10. Customers who ordered:", list(Customer.objects.filter(orders__isnull=False).distinct()))
