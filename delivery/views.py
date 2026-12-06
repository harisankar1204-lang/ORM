from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Restaurant, Customer, Order, OrderItem


def restaurant_list(request):
    restaurants = Restaurant.objects.filter(is_open=True).order_by('-rating')
    q = request.GET.get('q')
    if q:
        restaurants = restaurants.filter(Q(name__icontains=q) | Q(cuisine__icontains=q))
    return render(request, 'delivery/restaurant_list.html', {'restaurants': restaurants, 'q': q or ''})


def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    items = restaurant.menu_items.filter(available=True)

    if request.method == 'POST':
        customer, _ = Customer.objects.get_or_create(
            phone=request.POST['phone'],
            defaults={'name': request.POST['name'], 'address': request.POST['address']},
        )
        order = Order.objects.create(customer=customer, restaurant=restaurant)
        for item in items:
            qty = int(request.POST.get(f'qty_{item.id}', 0) or 0)
            if qty > 0:
                OrderItem.objects.create(order=order, menu_item=item, quantity=qty)
        if not order.items.exists():
            order.delete()
            return render(request, 'delivery/restaurant_detail.html',
                          {'restaurant': restaurant, 'items': items, 'error': 'Select at least one item.'})
        return redirect('order_detail', pk=order.pk)

    return render(request, 'delivery/restaurant_detail.html', {'restaurant': restaurant, 'items': items})


def order_list(request):
    orders = Order.objects.select_related('customer', 'restaurant').order_by('-created_at')
    return render(request, 'delivery/order_list.html', {'orders': orders})


def order_detail(request, pk):
    order = get_object_or_404(Order.objects.select_related('customer', 'restaurant'), pk=pk)
    if request.method == 'POST':
        order.status = request.POST['status']
        order.save()
        return redirect('order_detail', pk=pk)
    return render(request, 'delivery/order_detail.html',
                  {'order': order, 'statuses': Order.STATUS_CHOICES})
